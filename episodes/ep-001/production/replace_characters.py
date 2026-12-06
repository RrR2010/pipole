"""Insert the private character rigs and transfer the EP-001 performance in Blender 5.2."""

import argparse
import math
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Quaternion, Vector

BOY_RIG = "RIG • Pipolê"
DOG_RIG = "RIG • Cachorro do Pipolê"
MIXAMO = "mixamorig:"
Z_AXIS = Vector((0, 0, 1))
X_AXIS = Vector((1, 0, 0))
SIDES = ((-1, "Right", "L"), (1, "Left", "R"))
PROOF_TIMES = {
    "01_entrada": 2.5, "02_lanterna": 6.30, "03_sombra_grande": 40.0,
    "04_sombra_pequena": 25.0, "05_refrao": 58.0, "06_aceno": 87.5,
}


def frame_at(seconds):
    """Return the nearest frame on the 24 fps timeline."""
    return round(24 * seconds) + 1


def ease(value):
    """Smoothly interpolate from zero to one over a normalized interval."""
    value = max(0.0, min(1.0, value))
    return value * value * (3 - 2 * value)


def window(time, start, end, ramp):
    """Blend a performance accent in and out without a velocity jump."""
    return ease((time - start) / ramp) * ease((end - time) / ramp)


def descendants(parent):
    """Visit children recursively while preserving their object parenting."""
    for child in parent.children:
        yield child
        yield from descendants(child)


def append_actor(path, name, root, scale):
    """Append the editable character and facial controls, excluding studio objects."""
    with bpy.data.libraries.load(str(path.resolve()), link=False) as (source, result):
        if name not in source.objects:
            raise ValueError(f"{path.name} is missing armature {name!r}.")
        # Appending the source objects together resolves facial driver and rig references.
        result.objects = source.objects
    objects = [obj for obj in result.objects if obj is not None]
    actor = next(obj for obj in objects if obj.name == name)
    keep = {actor}
    keep.update(obj for obj in actor.children if obj.type == "MESH" or obj.name == "CTRL • Rosto")
    for obj in objects:
        if obj not in keep and obj.type == "MESH":
            # The source proof prop is a separate subtree.
            if obj.parent is not None and obj.parent.name.startswith("Lanterna •"):
                obj.hide_render = True
    collection = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(collection)
    for obj in keep:
        collection.objects.link(obj)
        obj.hide_render = False
        obj.hide_viewport = False
    bpy.data.batch_remove(ids=[obj for obj in objects if obj not in keep])
    actor.parent = root
    actor.matrix_parent_inverse = Matrix.Identity(4)
    actor.location = (0, 0, 0)
    actor.rotation_euler = (0, 0, 0)
    actor.scale = (scale,) * 3
    actor.animation_data_clear()
    actor.data.pose_position = "POSE"
    for bone in actor.pose.bones:
        bone.matrix_basis = Matrix.Identity(4)
        bone.rotation_mode = "QUATERNION"
    for obj in descendants(root):
        if obj.type == "MESH" and obj not in keep:
            obj.hide_render = True
            obj.hide_set(True)
    return actor


def key_rotation(bone, rotation, frame, history):
    """Bake a rotation and keep quaternion signs continuous across samples."""
    previous = history.get(bone.name)
    if previous is not None and previous.dot(rotation) < 0:
        rotation.negate()
    history[bone.name] = rotation.copy()
    bone.rotation_quaternion = rotation
    bone.keyframe_insert("rotation_quaternion", frame=frame, group=bone.name)


def rest_delta(bone, rotation, frame, history):
    """Express an armature-space rotation in a bone's rest axes."""
    axes = bone.bone.matrix_local.to_quaternion()
    key_rotation(bone, axes.inverted() @ rotation @ axes, frame, history)


def offset_ik(bone, offset, frame):
    """Move a paw or foot target in the armature's rest coordinates."""
    bone.location = bone.bone.matrix_local.to_quaternion().inverted() @ offset
    bone.keyframe_insert("location", frame=frame, group=bone.name)


def align(rest, head, direction, reference):
    """Rotate a rest bone toward a limb segment with a stable reference rotation."""
    rest_rotation = rest.matrix_local.to_quaternion()
    basis = reference @ rest_rotation
    swing = (basis @ Vector((0, 1, 0))).rotation_difference(direction.normalized())
    return Matrix.Translation(head) @ (swing @ basis).to_matrix().to_4x4()


def pose_matrix(bone, matrix, parent_matrix, frame, history):
    """Write an armature-space bone rotation relative to its posed parent."""
    basis = bone.bone.convert_local_to_pose(
        matrix, bone.bone.matrix_local,
        parent_matrix=parent_matrix, parent_matrix_local=bone.parent.bone.matrix_local,
        invert=True,
    )
    key_rotation(bone, basis.to_quaternion(), frame, history)


def solve_arm(upper, forearm, hand, shoulder_pose, target, wrist_rotation, pole, frame, history):
    """Solve a two-segment arm and return the final wrist position."""
    parent_rest = upper.parent.bone.matrix_local
    shoulder = (shoulder_pose @ parent_rest.inverted() @ upper.bone.matrix_local).translation
    direction = (target - shoulder).normalized()
    upper_length, fore_length = upper.bone.length, forearm.bone.length
    distance = max(abs(upper_length - fore_length) + 0.001,
                   min((target - shoulder).length, upper_length + fore_length - 0.001))
    wrist = shoulder + direction * distance
    along = (upper_length**2 - fore_length**2 + distance**2) / (2 * distance)
    bend = (pole - direction * pole.dot(direction)).normalized()
    elbow = shoulder + along * direction + math.sqrt(max(0, upper_length**2 - along**2)) * bend
    reference = (wrist_rotation @ hand.bone.matrix_local.to_quaternion().inverted())
    upper_pose = align(upper.bone, shoulder, elbow - shoulder, reference)
    fore_pose = align(forearm.bone, elbow, wrist - elbow, reference)
    hand_pose = Matrix.Translation(wrist) @ wrist_rotation.to_matrix().to_4x4()
    pose_matrix(upper, upper_pose, shoulder_pose, frame, history)
    pose_matrix(forearm, fore_pose, upper_pose, frame, history)
    pose_matrix(hand, hand_pose, fore_pose, frame, history)
    return wrist


def transfer_boy(actor, objects, frame, time, history):
    """Transfer eye line, grounded steps, gestures and the flashlight interaction."""
    bones = actor.pose.bones
    scale = actor.scale.x
    root_inverse = actor.parent.matrix_world.inverted()
    to_rig = lambda point: (root_inverse @ point) / scale
    lean = window(time, 4.2, 7.0, 0.72)
    hips = bones[MIXAMO + "Hips"]
    pivot = hips.bone.head_local.copy()
    tilt = Quaternion(X_AXIS, 0.70 * lean)
    hips_shift = Vector((0, -0.055 * lean, -0.049 * lean))
    body_delta = Matrix.Translation(pivot + hips_shift) @ tilt.to_matrix().to_4x4() @ Matrix.Translation(-pivot)
    rest_delta(hips, tilt, frame, history)
    offset_ik(hips, hips_shift, frame)
    gaze = objects["Child · gaze"].rotation_euler.to_quaternion()
    head = bones[MIXAMO + "Head"]
    rest_delta(head, Quaternion(X_AXIS, -0.32 * lean) @ gaze, frame, history)

    for sign, side, _ in SIDES:
        foot = bones[f"CTRL_Foot_{side}"]
        shoe = objects[f"Child shoe {sign}"].location
        foot_delta = (shoe - Vector((sign * 0.17, -0.105, 0.13))) / scale
        offset_ik(foot, foot_delta, frame)
        upper, fore, hand = (bones[f"{MIXAMO}{side}{part}"] for part in ("Arm", "ForeArm", "Hand"))
        arm = objects[f"Child · arm {sign}"]
        hand_marker = objects[f"Child hand {sign}"]
        palm = to_rig(hand_marker.matrix_world.translation)
        neutral = Quaternion(Vector((0, 1, 0)), sign * math.pi / 2)
        gesture = arm.rotation_euler.to_quaternion() @ neutral
        interaction = window(time, 5.08, 6.84, 0.40) if sign == -1 else 0.0
        grip = (1 - ease((time - 5.02) / 0.35)) if sign == -1 else 0.0
        rest_direction = (hand.bone.tail_local - hand.bone.head_local).normalized()
        palm_offset = rest_direction * 0.037
        wrist_rotation = gesture @ hand.bone.matrix_local.to_quaternion()
        wrist_target = palm - gesture @ palm_offset
        if grip:
            # The palm sits against the grip while curved fingers wrap over it.
            grip_obj = objects["Flashlight.Grip contact"]
            contact = to_rig(grip_obj.matrix_world.translation)
            palm = contact + Vector((-0.048, 0.0, 0.011))
            curl_dir = Vector((0.42, -0.88, -0.25)).normalized()
            gripping = (gesture @ rest_direction).rotation_difference(curl_dir) @ gesture
            wrist_rotation = wrist_rotation.slerp(gripping @ hand.bone.matrix_local.to_quaternion(), grip)
            wrist_target = wrist_target.lerp(palm - gripping @ palm_offset, grip)
        if interaction:
            button = objects["Flashlight.Button"]
            top = button.matrix_world @ Vector((0, 0, 0.013))
            touch = window(time, 5.82, 6.66, 0.32)
            tip = to_rig(top + Z_AXIS * (0.009 + 0.089 * (1 - touch)))
            index = bones[f"{MIXAMO}{side}HandIndex4"].bone.head_local
            index_offset = index - hand.bone.head_local
            pointing = neutral
            direction = Vector((0.02, -0.75, -0.66)).normalized()
            pointing = (pointing @ index_offset).rotation_difference(direction) @ pointing
            wrist_target = wrist_target.lerp(tip - pointing @ index_offset, interaction)
            wrist_rotation = wrist_rotation.slerp(pointing @ hand.bone.matrix_local.to_quaternion(), interaction)
        hand_parent = body_delta @ upper.parent.bone.matrix_local
        pole = Vector((sign * 0.68, 0.72, -0.25))
        solve_arm(upper, fore, hand, hand_parent, wrist_target, wrist_rotation, pole, frame, history)
        for finger in ("Middle", "Ring", "Pinky", "Index"):
            amount = 0.50 * grip + (0.62 * interaction if finger != "Index" else 0.0)
            for joint in (1, 2, 3):
                digit = bones[f"{MIXAMO}{side}Hand{finger}{joint}"]
                rest_axis = Vector((0, 0, sign))
                rest_delta(digit, Quaternion(rest_axis, -amount), frame, history)

    control = bpy.data.objects["CTRL • Rosto"]
    mouth = objects["Child smile proxy"].scale.z
    blink = max(window(time, start, start + 0.18, 0.085)
                for start in (1.9, 7.9, 14.8, 25.3, 34.1, 48.6, 64.8, 80.3, 86.0))
    for prop, value in (("Sorriso", 0.32 if time < 7 else 0.43),
                        ("Boca O", min(0.60, max(0, (mouth - 0.027) * 25))),
                        ("Piscar", blink)):
        control[prop] = value
        control.keyframe_insert(f'["{prop}"]', frame=frame)


def transfer_dog(actor, objects, frame, history):
    """Transfer locomotion, reactions and the raised paw to the quadruped rig."""
    bones = actor.pose.bones
    body = objects["Puppy · body and bow"]
    offset_ik(bones["Quadril"], (body.location - Vector((0, 0, 0.63))) / actor.scale.x, frame)
    rest_delta(bones["Quadril"], body.rotation_euler.to_quaternion(), frame, history)
    gaze = objects["Puppy · gaze"].rotation_euler.to_quaternion()
    rest_delta(bones["Cabeca"], gaze, frame, history)
    tail = objects["Puppy · wag"].rotation_euler.to_quaternion()
    for part, weight in (("Rabo_01", 0.72), ("Rabo_02", 0.28)):
        rest_delta(bones[part], Quaternion().slerp(tail, weight), frame, history)
    for sign, _, side in SIDES:
        ear = objects[f"Puppy · ear {sign}"].rotation_euler.to_quaternion()
        rest_delta(bones[f"Orelha_01.{side}"], Quaternion().slerp(ear, 0.48), frame, history)
        rest_delta(bones[f"Orelha_02.{side}"], Quaternion().slerp(ear, 0.32), frame, history)
        for end, label in ((-1, "Frente"), (1, "Tras")):
            proxy = objects[f"Puppy · leg {sign} {end}"]
            foot = bones[f"Pata_{label}.{side}"]
            rest = Vector((sign * 0.28, end * 0.35, 0.52))
            delta = (proxy.location - rest) / actor.scale.x
            rotation = proxy.rotation_euler.to_quaternion()
            if end == -1:
                delta += (rotation @ Vector((0, -0.02, -0.10))) - Vector((0, -0.02, -0.10))
            offset_ik(foot, delta, frame)
            rest_delta(foot, rotation, frame, history)


def set_curve_interpolation(obj):
    """Interpolate between baked frames and avoid overshoot on contact controls."""
    animation = obj.animation_data
    if animation is None or animation.action is None:
        return
    action = animation.action
    for layer in action.layers:
        for strip in layer.strips:
            channelbag = strip.channelbag(animation.action_slot)
            if channelbag:
                for curve in channelbag.fcurves:
                    for point in curve.keyframe_points:
                        point.interpolation = "LINEAR"


def main():
    """Bake editable rigs over the existing 24 fps production scene and render proofs."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--boy", type=Path, required=True)
    parser.add_argument("--dog", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--proofs", type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    scene = bpy.context.scene
    if scene.render.fps != 24 or scene.frame_end != 2148:
        raise ValueError("Open the 24 fps EP-001 production scene before running this script.")
    objects = bpy.data.objects
    scene.frame_set(1)
    boy = append_actor(args.boy, BOY_RIG, objects["Child · planted stance"], 2.10)
    dog = append_actor(args.dog, DOG_RIG, objects["Puppy · travel"], 1.39)
    for bone in boy.pose.bones:
        for constraint in bone.constraints:
            constraint.influence = 1.0
    boy_history, dog_history = {}, {}
    frames = sorted({*range(scene.frame_start, scene.frame_end + 1, 2), scene.frame_end,
                     *range(frame_at(5.1), frame_at(6.9) + 1)})
    for frame in frames:
        scene.frame_set(frame)
        transfer_boy(boy, objects, frame, (frame - 1) / 24, boy_history)
        transfer_dog(dog, objects, frame, dog_history)
    bpy.data.objects["CTRL • Rosto"].animation_data.action.name = "EP001 · Pipolê facial cues"
    boy.animation_data.action.name = "EP001 · Pipolê performance"
    dog.animation_data.action.name = "EP001 · Puppy performance"
    for obj in (boy, dog, objects["CTRL • Rosto"]):
        set_curve_interpolation(obj)
    for actor in (boy, dog):
        for mesh in (o for o in actor.children if o.type == "MESH"):
            for material in mesh.data.materials:
                if material and material.node_tree:
                    for node in material.node_tree.nodes:
                        if node.type == "TEX_IMAGE" and node.image and not node.image.packed_file:
                            node.image.pack()
    external = [identifier.name for identifier in bpy.data.user_map() if identifier.library and not identifier.library.packed_file]
    if external:
        raise RuntimeError(f"Unpacked linked data: {external}")
    scene.frame_set(1)
    bpy.ops.object.select_all(action="DESELECT")
    boy.select_set(True)
    bpy.context.view_layer.objects.active = boy
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output.resolve()), compress=True)
    if args.proofs:
        args.proofs.mkdir(parents=True, exist_ok=True)
        scene.render.resolution_percentage = 42
        scene.cycles.samples = 16
        scene.cycles.use_denoising = True
        for label, time in PROOF_TIMES.items():
            scene.frame_set(frame_at(time))
            scene.render.filepath = str((args.proofs / f"{label}.png").resolve())
            bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()

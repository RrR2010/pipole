"""Check the EP-001 rig handoff and compare its picture timing to the source."""

import argparse
import json
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from replace_characters import BOY_RIG, DOG_RIG, MIXAMO, frame_at


def timing(scene):
    """Capture the editorial cuts, camera and flashlight state at every source frame."""
    markers = sorted(
        (marker.frame, marker.name, marker.camera.name if marker.camera else "")
        for marker in scene.timeline_markers
    )
    frames = []
    for frame in range(scene.frame_start, scene.frame_end + 1, 4):
        scene.frame_set(frame)
        light = scene.objects["Flashlight.Light"]
        button = scene.objects["Flashlight.Button"]
        frames.append([
            scene.camera.name,
            [round(value, 5) for row in scene.camera.matrix_world for value in row],
            [round(value, 5) for row in light.matrix_world for value in row],
            round(light.data.energy, 4),
            [round(value, 5) for row in button.matrix_world for value in row],
        ])
    return {"markers": [list(marker) for marker in markers], "frames": frames}


def verify(scene):
    """Validate editable materials, the button press, gestures and paw lift."""
    assert (scene.render.fps, scene.frame_end, scene.frame_step) == (24, 2148, 1)
    assert all(obj.library is None for obj in scene.objects), "Unexpected linked scene object."
    boy, dog = (scene.objects[name] for name in (BOY_RIG, DOG_RIG))
    for actor, mesh_name in ((boy, "Pipolê • materiais editáveis"), (dog, "Cachorro • malha alinhada")):
        assert actor.animation_data.action, actor.name
        assert scene.objects[mesh_name].parent == actor
        for mesh in (obj for obj in actor.children if obj.type == "MESH"):
            assert not mesh.hide_render, mesh.name
            for material in mesh.data.materials:
                if material and material.node_tree:
                    for node in material.node_tree.nodes:
                        if node.type == "TEX_IMAGE" and node.image:
                            assert node.image.packed_file, node.image.name

    def joint(actor, name):
        """Read an animated joint in scene coordinates."""
        return actor.matrix_world @ actor.pose.bones[name].head

    def hand_span(time):
        """Measure the distance between both wrists at a gesture cue."""
        scene.frame_set(frame_at(time))
        return (joint(boy, MIXAMO + "RightHand") - joint(boy, MIXAMO + "LeftHand")).length

    scene.frame_set(frame_at(6.29))
    button = scene.objects["Flashlight.Button"].matrix_world @ Vector((0, 0, 0.013))
    assert (joint(boy, MIXAMO + "RightHandIndex4") - button).length < 0.025, "Button press missed."
    assert hand_span(52.66) > hand_span(47.33) + 0.45, "Size gestures should differ."
    scene.frame_set(frame_at(85))
    planted = joint(dog, "Frente_03.L").z
    scene.frame_set(frame_at(87.5))
    assert joint(dog, "Frente_03.L").z > planted + 0.14, "Raised paw cue missed."


def main():
    """Save the production timing snapshot or validate the integrated scene against it."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--capture", type=Path)
    mode.add_argument("--reference", type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    scene = bpy.context.scene
    if args.capture:
        args.capture.write_text(json.dumps(timing(scene)), encoding="utf-8")
    else:
        assert timing(scene) == json.loads(args.reference.read_text(encoding="utf-8")), (
            "Camera or flashlight timing differs from the production scene."
        )
        verify(scene)
        print("PASS: cuts, camera and flashlight, packed textures, button, gestures and paw wave.")


if __name__ == "__main__":
    main()

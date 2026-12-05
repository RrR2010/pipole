"""Build the editable Blender proxy shot for Pipolê prototype 001."""

import argparse
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

FPS = 24
Vec3 = tuple[float, float, float]


def material(name: str, rgb: Vec3) -> bpy.types.Material:
    """Create a matte proxy material from linear RGB values."""
    result = bpy.data.materials.new(name)
    result.diffuse_color = (*rgb, 1.0)
    result.use_nodes = True
    result.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*rgb, 1)
    result.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
    return result


def group(name: str, location: Vec3, parent: bpy.types.Object | None = None) -> bpy.types.Object:
    """Create an editable transform control."""
    obj = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(obj)
    obj.parent = parent
    obj.location = location
    obj.empty_display_size = 0.18
    return obj


def ellipsoid(name: str, parent: bpy.types.Object, location: Vec3, scale: Vec3,
              surface: bpy.types.Material, rotation: Vec3 = (0, 0, 0)) -> bpy.types.Object:
    """Add a shaded primitive with transforms relative to its acting control."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12)
    obj = bpy.context.object
    obj.name = name
    obj.parent = parent
    obj.location, obj.scale = location, scale
    obj.rotation_euler = tuple(math.radians(value) for value in rotation)
    obj.data.materials.append(surface)
    for polygon in obj.data.polygons:
        polygon.use_smooth = True
    return obj


def keys(obj: bpy.types.Object, track: str, points: list[tuple[float, Vec3]]) -> None:
    """Insert eased keys at edit seconds and preserve a shared timeline."""
    for second, values in points:
        if track == "rotation_euler":
            values = tuple(math.radians(value) for value in values)
        setattr(obj, track, values)
        obj.keyframe_insert(track, frame=round(second * FPS) + 1)
    for curve in obj.animation_data.action.fcurves:
        for point in curve.keyframe_points:
            point.handle_left_type = "AUTO_CLAMPED"
            point.handle_right_type = "AUTO_CLAMPED"


def puppy() -> None:
    """Build and animate the puppy from independent primitive controls."""
    ochre = material("Puppy · biscuit", (0.65, 0.29, 0.087))
    cocoa = material("Puppy · dark ears", (0.26, 0.071, 0.025))
    cream = material("Puppy · muzzle", (0.89, 0.68, 0.40))
    ink = material("Puppy · eyes and nose", (0.018, 0.012, 0.017))
    glint = material("Puppy · eye glint", (0.95, 0.92, 0.75))
    teal = material("Puppy · collar", (0.035, 0.36, 0.32))

    root = group("Puppy · travel", (-1.12, -0.14, 0))
    body = group("Puppy · body and bow", (0, 0, 0.63), root)
    ellipsoid("Body", body, (0, 0.04, 0), (0.43, 0.65, 0.35), ochre)
    ellipsoid("Chest", body, (0, -0.31, -0.035), (0.32, 0.34, 0.32), cream)
    ellipsoid("Collar", body, (0, -0.43, 0.13), (0.31, 0.16, 0.18), teal)
    head = group("Puppy · gaze", (0, -0.53, 0.32), body)
    ellipsoid("Head", head, (0, -0.08, 0.10), (0.44, 0.36, 0.39), ochre)
    ellipsoid("Muzzle", head, (0, -0.34, -0.015), (0.31, 0.24, 0.19), cream)
    ellipsoid("Nose", head, (0, -0.56, 0.04), (0.115, 0.072, 0.064), ink)
    for side in (-1, 1):
        ear = group(f"Puppy · ear {side}", (side * 0.32, -0.07, 0.32), head)
        ellipsoid(f"Floppy ear {side}", ear, (side * 0.06, 0.013, -0.17),
                  (0.15, 0.15, 0.29), cocoa, (0, side * -19, 0))
        ellipsoid(f"Eye {side}", head, (side * 0.18, -0.36, 0.17),
                  (0.073, 0.038, 0.085), ink)
        ellipsoid(f"Eye glint {side}", head, (side * 0.18 + 0.018, -0.395, 0.195),
                  (0.018, 0.014, 0.019), glint)
        keys(ear, "rotation_euler", [(0, (0, 0, 0)), (14.67, (-25, 0, 0)),
                                    (15.25, (22, 0, 0)), (15.63, (0, 0, 0))])

    tail = group("Puppy · wag", (0, 0.52, 0.14), body)
    ellipsoid("Tail base", tail, (0, 0.16, 0.21), (0.10, 0.11, 0.29), ochre, (-29, 0, 0))
    ellipsoid("Tail tip", tail, (0, 0.26, 0.39), (0.098, 0.112, 0.13), cocoa, (-23, 0, 0))

    for side in (-1, 1):
        for front in (-1, 1):
            paw = group(f"Puppy · leg {side} {front}", (side * 0.28, front * 0.35, 0.52), root)
            ellipsoid(f"Leg {side} {front}", paw, (0, 0, -0.21),
                      (0.117, 0.127, 0.25), ochre)
            ellipsoid(f"Paw {side} {front}", paw, (0, -0.065, -0.43),
                      (0.144, 0.184, 0.088), cream if front == -1 else ochre)
            direction = side * front
            points = [(0, (0, 0, 0)), (1.18, (direction * 22, 0, 0)),
                      (1.51, (-direction * 18, 0, 0)), (1.88, (direction * 18, 0, 0)),
                      (2.48, (0, 0, 0)), (7.48, (0, 0, 0)),
                      (7.83, (0, side * (19 if front == -1 else 10), 0)),
                      (8.08, (0, 0, 0)), (14.45, (0, 0, 0)),
                      (14.81, (front * 23, 0, 0)), (15.25, (0, 0, 0))]
            keys(paw, "rotation_euler", points)
            if front == -1:
                keys(paw, "location", [(15.25, (side * 0.28, -0.35, 0.52)),
                                       (16.9, (side * 0.28, -0.43, 0.42))])

    keys(root, "location", [(0, (-1.12, -0.14, 0)), (0.75, (-1.12, -0.14, 0)),
                            (1.17, (-0.76, -0.11, 0.07)), (1.37, (-0.55, -0.11, 0)),
                            (1.76, (-0.24, -0.09, 0.075)), (2.12, (0.06, -0.09, 0)),
                            (7.49, (0.06, -0.09, 0)), (7.81, (0.50, -0.09, 0.10)),
                            (8.08, (1.02, -0.09, 0)), (14.43, (1.02, -0.09, 0)),
                            (14.79, (1.05, -0.09, 0.65)), (15.25, (1.09, -0.09, 0))])
    keys(root, "rotation_euler", [(0, (0, 0, 65)), (2.25, (0, 0, 15)),
                                  (4.5, (0, 0, 29)), (7.3, (0, 0, 17)),
                                  (8.08, (0, 0, 17)), (9.35, (0, 0, 41)),
                                  (14.38, (0, 0, 23)), (16.4, (0, 0, 55))])
    keys(head, "rotation_euler", [(0, (0, 0, 0)), (3.2, (0, 0, 0)),
                                  (4.5, (27, -8, 28)), (5.4, (22, 11, 30)),
                                  (7.6, (13, 0, 9)), (9.2, (22, -23, 19)),
                                  (12.4, (12, -5, 15)), (14.1, (15, 0, 26)),
                                  (14.81, (-11, 0, 5)), (15.6, (27, 6, 25)),
                                  (17.04, (-20, -10, 22)), (18.2, (-20, 8, 22))])
    keys(body, "location", [(0, (0, 0, 0.63)), (13.7, (0, 0, 0.63)),
                             (14.35, (0, 0, 0.50)), (14.52, (0, 0, 0.63)),
                             (15.25, (0, 0, 0.52)), (15.54, (0, 0, 0.63)),
                             (16.95, (0, 0, 0.50)), (19.6, (0, 0, 0.50))])
    keys(body, "rotation_euler", [(0, (0, 0, 0)), (13.8, (0, 0, 0)),
                                    (14.38, (13, 0, 0)), (14.80, (-10, 0, 0)),
                                    (15.58, (0, 0, 0)), (16.95, (24, 0, 0))])
    wag_points = [(0, (0, 0, 0)), (2.18, (0, 0, 20)), (2.5, (0, 0, -24)),
                  (2.83, (0, 0, 14)), (3.21, (0, 0, 0))]
    wag_points.extend((16.45 + i * 0.17, (0, 0, 35 * (-1) ** i)) for i in range(20))
    keys(tail, "rotation_euler", wag_points)


def child() -> None:
    """Build a child proxy with clear glance and arm direction."""
    skin = material("Child · warm skin", (0.65, 0.34, 0.19))
    hair = material("Child · brown hair", (0.096, 0.043, 0.028))
    shirt = material("Child · green shirt", (0.044, 0.31, 0.24))
    shorts = material("Child · mulberry shorts", (0.25, 0.09, 0.23))
    shoe = material("Child · shoes", (0.43, 0.15, 0.073))
    eye = material("Child · eyes", (0.018, 0.010, 0.013))
    root = group("Child · travel", (-3.0, 0.35, 0))
    ellipsoid("Child torso", root, (0, 0, 1.0), (0.33, 0.23, 0.43), shirt)
    ellipsoid("Child shorts", root, (0, -0.005, 0.67), (0.33, 0.22, 0.20), shorts)
    for side in (-1, 1):
        ellipsoid(f"Child leg {side}", root, (side * 0.17, 0, 0.39), (0.12, 0.139, 0.28), skin)
        ellipsoid(f"Child shoe {side}", root, (side * 0.17, -0.105, 0.13), (0.14, 0.21, 0.13), shoe)
    head = group("Child · gaze", (0, -0.03, 1.38), root)
    ellipsoid("Child face", head, (0, -0.01, 0.29), (0.38, 0.32, 0.43), skin)
    ellipsoid("Child hair cap", head, (0, 0.051, 0.42), (0.384, 0.325, 0.34), hair)
    ellipsoid("Child fringe", head, (-0.10, -0.22, 0.49), (0.245, 0.153, 0.17), hair, (0, -20, -10))
    for side in (-1, 1):
        ellipsoid(f"Child eye {side}", head, (0.139 * side, -0.296, 0.292),
                  (0.041, 0.032, 0.052), eye)
    ellipsoid("Child nose", head, (0, -0.333, 0.235), (0.054, 0.067, 0.06), skin)
    ellipsoid("Child smile proxy", head, (0, -0.307, 0.165), (0.080, 0.025, 0.027), hair)
    for side in (-1, 1):
        arm = group(f"Child · arm {side}", (side * 0.30, 0, 1.19), root)
        ellipsoid(f"Child sleeve {side}", arm, (0, -0.005, -0.11), (0.131, 0.137, 0.19), shirt)
        ellipsoid(f"Child forearm {side}", arm, (0, -0.013, -0.31), (0.084, 0.10, 0.182), skin)
        ellipsoid(f"Child hand {side}", arm, (0, -0.022, -0.47), (0.095, 0.105, 0.099), skin)
        if side == 1:
            keys(arm, "rotation_euler", [(0, (0, -13, 0)), (5.25, (0, -13, 0)),
                                         (5.75, (-18, -58, -9)), (7.25, (-18, -58, -9)),
                                         (8.8, (0, -13, 0)), (16.8, (-12, -37, 0)),
                                         (19, (0, -13, 0))])
    keys(root, "location", [(0, (-3.0, 0.35, 0)), (1.55, (-2.65, 0.33, 0.023)),
                             (2.43, (-2.40, 0.31, 0))])
    keys(root, "rotation_euler", [(0, (0, 0, 35)), (2.65, (0, 0, 33)),
                                   (11.05, (0, 0, 31)), (11.6, (0, 0, 11)),
                                   (12.7, (0, 0, 11)), (13.23, (0, 0, 33))])
    keys(head, "rotation_euler", [(0, (0, 0, 0)), (4.4, (20, -6, 12)),
                                   (10.92, (16, -7, 12)), (11.45, (-9, 3, -10)),
                                   (12.66, (-9, 3, -10)), (13.19, (20, -7, 18)),
                                   (16.8, (13, -9, 16)), (17.3, (10, 8, 16)),
                                   (17.8, (16, -8, 15)), (19, (15, -4, 15))])


def aim(obj: bpy.types.Object, target: Vec3) -> None:
    """Point a camera or light along its local negative Z axis."""
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def build(width: int, output: Path) -> None:
    """Set up an orthographic shot with a real directional shadow."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 2
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 1
    scene.cycles.diffuse_bounces = 0
    scene.render.fps = FPS
    scene.frame_start, scene.frame_end, scene.frame_step = 1, 480, 2
    scene.render.resolution_x, scene.render.resolution_y = width, width * 9 // 16
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    output.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(output / "frame_")
    scene.view_settings.view_transform = "AgX"

    world = bpy.data.worlds.new("Soft daylight")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.54, 0.66, 0.76, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.29
    scene.world = world
    bpy.ops.mesh.primitive_plane_add(size=200)
    floor = bpy.context.object
    floor.name = "Sunny yard · ground"
    floor.data.materials.append(material("Warm sand", (0.73, 0.55, 0.33)))
    bpy.ops.object.light_add(type="SUN", location=(-7.0, -2.55, 6.4))
    sun = bpy.context.object
    sun.name = "Fixed sunlight · shadow test"
    sun.data.energy = 2.65
    sun.data.angle = 0.018
    aim(sun, (0, 0, 0))

    puppy()
    child()
    bpy.ops.object.camera_add(location=(0, -10, 9.3))
    camera = bpy.context.object
    camera.name = "Wide framing · first scene"
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 8.55
    aim(camera, (0.19, 0.2, 0.65))
    scene.camera = camera
    for second, name in [(0, "Enter"), (4.5, "Notice"), (5.8, "Line 010"),
                         (8.08, "Step Contact"), (11.2, "Line 020"), (14.43, "Takeoff"),
                         (15.25, "Hop Contact"), (16.95, "Play Bow")]:
        scene.timeline_markers.new(name, frame=round(second * FPS) + 1)
    scene.frame_set(1)


def main() -> None:
    """Save the source scene and optionally render an inspectable still."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blend", required=True, type=Path)
    parser.add_argument("--frames", required=True, type=Path)
    parser.add_argument("--width", default=480, type=int)
    parser.add_argument("--sample-frame", type=int)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    build(args.width, args.frames.resolve())
    args.blend.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(args.blend.resolve()))
    if args.sample_frame is not None:
        scene = bpy.context.scene
        scene.frame_set(args.sample_frame)
        scene.render.filepath = str(args.frames.resolve() / f"sample_{args.sample_frame:04}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()

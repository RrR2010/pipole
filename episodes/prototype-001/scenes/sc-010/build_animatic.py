"""Build the editable Blender proxy shot for Pipolê prototype 001."""

import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from timing import DURATION, FPS, edit_time

import bpy
from mathutils import Vector

Vec3 = tuple[float, float, float]


def material(name: str, rgb: Vec3) -> bpy.types.Material:
    """Create a matte proxy material from linear RGB values."""
    result = bpy.data.materials.new(name)
    result.diffuse_color = (*rgb, 1.0)
    result.use_nodes = True
    surface = result.node_tree.nodes["Principled BSDF"]
    surface.inputs["Base Color"].default_value = (*rgb, 1)
    surface.inputs["Roughness"].default_value = 0.9
    surface.inputs["Specular IOR Level"].default_value = 0
    # A matte emissive floor and faces provide stable fill without world sampling.
    surface.inputs["Emission Color"].default_value = (*rgb, 1)
    surface.inputs["Emission Strength"].default_value = 0.36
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
        obj.keyframe_insert(track, frame=round(edit_time(second) * FPS) + 1)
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

    root = group("Puppy · travel", (0.02, -0.09, 0))
    root.rotation_euler.z = math.radians(12)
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
        keys(ear, "rotation_euler", [
            (0, (0, 0, 0)), (4.60, (0, 0, 0)), (4.79, (-16, -side * 117, 0)),
            (5.26, (-16, -side * 117, 0)), (5.63, (0, -side * 25, 0)),
            (6.07, (0, 0, 0)), (7.69, (0, 0, 0)), (7.82, (-24, -side * 21, 0)),
            (8.13, (14, 0, 0)), (8.33, (0, 0, 0)), (14.52, (0, 0, 0)),
            (14.79, (-23, -side * 21, 0)), (15.31, (14, 0, 0)), (15.51, (0, 0, 0)),
        ])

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
            keys(paw, "rotation_euler", [
                (0, (0, 0, 0)), (7.61, (0, 0, 0)),
                (7.83, (front * 19, 0, 0)), (8.08, (0, 0, 0)),
                (14.51, (0, 0, 0)), (14.79, (front * 25, 0, 0)),
                (15.25, (0, 0, 0)),
            ])

    # Only move the entire puppy between takeoff and touchdown.
    keys(root, "location", [
        (0, (0.02, -0.09, 0)), (7.58, (0.02, -0.09, 0)),
        (7.82, (0.42, -0.09, 0.34)), (8.08, (0.83, -0.09, 0)),
        (14.43, (0.83, -0.09, 0)), (14.82, (0.83, -0.09, 0.62)),
        (15.25, (0.83, -0.09, 0)),
    ])
    keys(head, "rotation_euler", [
        (0, (0, 0, 0)), (3.80, (0, 0, 0)), (4.46, (32, 0, 58)),
        (4.60, (32, 0, 58)), (4.79, (-22, -8, 10)),
        (5.26, (-22, -8, 10)), (5.70, (12, -8, 41)), (6.61, (18, -17, 45)),
        (7.42, (18, -17, 45)), (7.83, (-2, 0, 27)), (8.34, (20, -9, 44)),
        (9.25, (14, 13, 48)), (10.92, (14, 13, 48)), (11.44, (2, -4, -26)),
        (13.27, (2, -4, -26)), (13.58, (15, 0, 33)),
        (14.82, (-18, 0, 16)), (15.68, (19, 5, 42)),
        (17.04, (-17, -10, 32)), (18.20, (-17, 8, 36)),
    ])
    keys(body, "location", [
        (0, (0, 0, 0.63)), (4.60, (0, 0, 0.63)), (4.79, (0, 0.14, 0.66)),
        (5.26, (0, 0.14, 0.66)), (6.15, (0, 0, 0.63)), (7.28, (0, 0, 0.63)),
        (7.55, (0, 0, 0.54)), (7.77, (0, 0, 0.63)), (8.13, (0, 0, 0.55)),
        (8.41, (0, 0, 0.63)), (13.67, (0, 0, 0.63)), (14.38, (0, 0, 0.48)),
        (14.57, (0, 0, 0.63)), (15.31, (0, 0, 0.51)), (15.61, (0, 0, 0.63)),
        (16.95, (0, 0.05, 0.53)),
    ])
    keys(body, "rotation_euler", [
        (0, (0, 0, 0)), (4.60, (0, 0, 0)), (4.79, (-12, 0, 0)),
        (5.26, (-12, 0, 0)), (6.15, (0, 0, 0)), (13.77, (0, 0, 0)),
        (14.38, (12, 0, 0)), (14.82, (-10, 0, 0)), (15.63, (0, 0, 0)),
        (16.95, (26, 0, 0)),
    ])
    wag_points = [(0, (0, 0, 12)), (0.55, (0, 0, -14)), (1.0, (0, 0, 10)),
                  (1.55, (0, 0, 0))]
    wag_points.extend((16.95 + i * 0.17, (0, 0, 39 * (-1) ** i)) for i in range(18))
    keys(tail, "rotation_euler", wag_points)


def child() -> None:
    """Build a child proxy with clear glance and arm direction."""
    skin = material("Child · warm skin", (0.65, 0.34, 0.19))
    hair = material("Child · brown hair", (0.096, 0.043, 0.028))
    shirt = material("Child · green shirt", (0.044, 0.31, 0.24))
    shorts = material("Child · mulberry shorts", (0.25, 0.09, 0.23))
    shoe = material("Child · shoes", (0.43, 0.15, 0.073))
    eye = material("Child · eyes", (0.018, 0.010, 0.013))
    root = group("Child · planted stance", (-2.40, 0.31, 0))
    root.rotation_euler.z = math.radians(26)
    ellipsoid("Child torso", root, (0, 0, 1.0), (0.33, 0.23, 0.43), shirt)
    ellipsoid("Child shorts", root, (0, -0.005, 0.67), (0.33, 0.22, 0.20), shorts)
    for side in (-1, 1):
        ellipsoid(f"Child leg {side}", root, (side * 0.17, 0, 0.39), (0.12, 0.139, 0.28), skin)
        ellipsoid(f"Child shoe {side}", root, (side * 0.17, -0.105, 0.13), (0.14, 0.21, 0.13), shoe)
    head = group("Child · gaze", (0, -0.03, 1.38), root)
    ellipsoid("Child face", head, (0, -0.01, 0.29), (0.38, 0.32, 0.43), skin)
    ellipsoid("Boy short haircut", head, (0, 0.045, 0.473), (0.378, 0.324, 0.286), hair)
    for side in (-1, 1):
        ellipsoid(f"Boy ear {side}", head, (side * 0.342, 0.025, 0.27),
                  (0.076, 0.083, 0.111), skin)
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
    keys(head, "rotation_euler", [(0, (0, 0, 0)), (4.4, (20, -6, 12)),
                                   (10.92, (16, -7, 12)), (11.45, (-9, 3, -10)),
                                   (12.66, (-9, 3, -10)), (13.19, (20, -7, 18)),
                                   (16.8, (13, -9, 16)), (17.3, (10, 8, 16)),
                                   (17.8, (16, -8, 15)), (19, (15, -4, 15))])


def aim(obj: bpy.types.Object, target: Vec3) -> None:
    """Point a camera or light along its local negative Z axis."""
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def build(width: int, output: Path, samples: int) -> None:
    """Set up an orthographic shot with a real directional shadow."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = False
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 1
    scene.cycles.diffuse_bounces = 0
    scene.render.fps = FPS
    scene.frame_start, scene.frame_end, scene.frame_step = 1, DURATION * FPS, 2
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
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0
    scene.world = world
    bpy.ops.mesh.primitive_plane_add(size=200)
    floor = bpy.context.object
    floor.name = "Sunny yard · ground"
    floor.data.materials.append(material("Warm sand", (0.73, 0.55, 0.33)))
    bpy.ops.object.light_add(type="SUN", location=(-6.7, 2.4, 7.8))
    sun = bpy.context.object
    sun.name = "Fixed sunlight · shadow test"
    sun.data.energy = 2.65
    sun.data.angle = 0
    aim(sun, (0, 0, 0))

    puppy()
    child()
    bpy.ops.object.camera_add(location=(2.0, -11, 6.65))
    camera = bpy.context.object
    camera.name = "Wide framing · first scene"
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 7.45
    aim(camera, (0.42, 0.06, 0.80))
    scene.camera = camera
    for second, name in [(0, "Planted Setup"), (4.46, "Gaze Reaches Shadow"), (4.60, "Startle"), (5.26, "Inspect"),
                         (5.8, "Line 010"), (7.58, "Side Hop Takeoff"), (8.08, "Side Hop Contact"),
                         (11.2, "Line 020"), (14.43, "Takeoff"),
                         (15.25, "Hop Contact"), (16.95, "Play Bow")]:
        scene.timeline_markers.new(name, frame=round(edit_time(second) * FPS) + 1)
    scene.frame_set(1)


def main() -> None:
    """Save the source scene and optionally render an inspectable still."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blend", required=True, type=Path)
    parser.add_argument("--frames", required=True, type=Path)
    parser.add_argument("--width", default=640, type=int)
    parser.add_argument("--samples", default=8, type=int)
    parser.add_argument("--sample-frame", type=int)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.width < 16 or args.width % 16 or args.samples < 1:
        parser.error("width must be a positive multiple of 16 and samples must be positive")
    build(args.width, args.frames.resolve(), args.samples)
    args.blend.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(args.blend.resolve()))
    if args.sample_frame is not None:
        scene = bpy.context.scene
        scene.frame_set(args.sample_frame)
        scene.render.filepath = str(args.frames.resolve() / f"sample_{args.sample_frame:04}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()

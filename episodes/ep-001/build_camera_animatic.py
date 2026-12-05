"""Build the editable camera animatic for The Giant Dog in Blender."""

import argparse
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "prototype-001" / "scenes" / "sc-010"))
from build_animatic import aim, child, ellipsoid, group, material, puppy

FPS = 24
DURATION = 47

SHOTS = (
    (0, "Set up the light", (7.7, -8.0, 5.9), (0.0, -0.1, 1.5), 35),
    (1.65, "Hand and flashlight", (0.6, -6.7, 2.30), (-1.32, -4.42, 0.66), 51),
    (3.15, "Back to the room", (7.7, -8.0, 5.9), (0.0, -0.1, 1.5), 35),
    (5, "The giant arrives", (6.2, -6.2, 3.4), (1.15, 1.25, 1.75), 29),
    (12, "Hold the proof", (8.0, -5.8, 4.3), (0.22, 0.5, 1.57), 27),
    (20, "Curiosity", (4.2, 2.2, 2.1), (-0.68, -0.16, 1.17), 39),
    (28, "Try again", (8.0, -5.8, 4.3), (0.22, 0.5, 1.57), 27),
    (38, "Two paws say hello", (5.4, -5.65, 3.35), (1.35, 1.6, 1.7), 28),
)


def frame(second: float) -> int:
    """Convert seconds to Blender's one-based frame index."""
    return round(second * FPS) + 1


def pose(name: str, channel: str, points: list[tuple[float, tuple]]) -> None:
    """Add eased blocking keys to a character control."""
    obj = bpy.data.objects[name]
    for second, value in points:
        if channel == "rotation_euler":
            value = tuple(math.radians(angle) for angle in value)
        setattr(obj, channel, value)
        obj.keyframe_insert(channel, frame=frame(second))
    for curve in obj.animation_data.action.fcurves:
        for key in curve.keyframe_points:
            key.handle_left_type = key.handle_right_type = "AUTO_CLAMPED"


def block(name: str, location: tuple, size: tuple, surface: bpy.types.Material) -> None:
    """Add a simple piece of the set."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name, obj.dimensions = name, size
    obj.data.materials.append(surface)


def cylinder(name: str, parent: bpy.types.Object, y: float, radius: float,
             depth: float, surface: bpy.types.Material) -> None:
    """Build one beveled cylindrical flashlight section along the beam axis."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=depth,
                                       location=(0, y, 0), rotation=(math.pi / 2, 0, 0))
    obj = bpy.context.object
    obj.name, obj.parent = name, parent
    obj.data.materials.append(surface)
    bevel = obj.modifiers.new("Soft rim", "BEVEL")
    bevel.width, bevel.segments = min(depth / 4, 0.025), 3
    obj.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")


def walk() -> None:
    """Animate alternating feet with world-space holds during each step."""
    approach = ((-2.3, -1.55, 0), (-0.3, -1.55, 0))
    retreat = (approach[1], (-0.3, 1.05, 0))
    passes = (
        (3.1, 5.0, 90, *approach),
        (12.5, 15.4, 180, *retreat),
        (29.0, 32.5, 0, *reversed(retreat)),
    )
    root_name = "Puppy · travel"
    pose(root_name, "location", [(time, point) for start, end, _, a, b in passes
                                 for time, point in ((start, a), (end, b))])
    pose(root_name, "rotation_euler", [
        (0, (0, 0, 90)), (5, (0, 0, 90)), (5.62, (0, 0, 128)),
        (11.7, (0, 0, 128)), (12.5, (0, 0, 180)),
        (15.4, (0, 0, 180)), (16.1, (0, 0, 128)),
        (27.8, (0, 0, 128)), (29, (0, 0, 0)),
        (32.5, (0, 0, 0)), (33.45, (0, 0, 128)),
    ])
    root = bpy.data.objects[root_name]
    scene = bpy.context.scene
    order = ((-1, -1), (1, 1), (1, -1), (-1, 1))
    for leg_index, (side, front) in enumerate(order):
        name = f"Puppy · leg {side} {front}"
        rest = Vector((side * 0.28, front * 0.35, 0.52))
        points = []
        for start, end, _, origin, destination in passes:
            first, last = frame(start), frame(end)
            scene.frame_set(first)
            inverse_rotation = root.rotation_euler.to_matrix().inverted()
            old_target = Vector(origin)
            swing = 6
            starts = list(range(first + leg_index * 3, last - swing - 3, 17))
            starts.append(last - swing - (3 - leg_index))
            for step_frame in range(first, last + 1):
                while len(starts) > 1 and step_frame >= starts[0] + swing:
                    finished = starts.pop(0)
                    scene.frame_set(finished + swing + 5)
                    old_target = root.location.copy()
                launch = starts[0]
                landing = launch + swing
                target_frame = last if len(starts) == 1 else min(last, landing + 5)
                scene.frame_set(target_frame)
                next_target = Vector(destination) if target_frame == last else root.location.copy()
                scene.frame_set(step_frame)
                t = min(1.0, max(0.0, (step_frame - launch) / swing))
                foot = old_target.lerp(next_target, t)
                correction = inverse_rotation @ (foot - root.location)
                correction.z += 0.16 * math.sin(math.pi * t)
                points.append(((step_frame - 1) / FPS, tuple(rest + correction)))
        pose(name, "location", points)


def build(output: Path) -> None:
    """Create one physical light and the shot sequence for the scene."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 2
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 1
    scene.cycles.diffuse_bounces = 1
    scene.world = bpy.data.worlds.new("Dark room")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0
    scene.render.resolution_x, scene.render.resolution_y = 640, 360
    scene.render.fps = FPS
    scene.frame_end = DURATION * FPS
    scene.render.filepath = str(output / "frame_")
    scene.render.image_settings.file_format = "PNG"

    block("Floor", (0, 0, -0.12), (35, 35, 0.24),
          material("Warm gray floor", (0.18, 0.13, 0.10)))
    block("Projection wall", (0.0, 4.5, 3.5), (21, 0.4, 7.0),
          material("Pale projection wall", (0.67, 0.60, 0.48)))
    flashlight = group("Flashlight housing", (-1.0, -4.2, 0.45))
    casing = material("Turquoise casing", (0.025, 0.32, 0.37))
    rubber = material("Dark rubber grip", (0.025, 0.035, 0.045))
    glass = material("Lens face", (0.88, 0.78, 0.56))
    cylinder("Main barrel", flashlight, -0.36, 0.15, 0.62, casing)
    cylinder("Rubber grip", flashlight, -0.43, 0.16, 0.34, rubber)
    cylinder("Bezel", flashlight, -0.055, 0.217, 0.22, casing)
    cylinder("Lens", flashlight, 0.064, 0.173, 0.024, glass)
    ellipsoid("Power button", flashlight, (0, -0.29, 0.153),
              (0.077, 0.093, 0.04), rubber)
    block("Flashlight support", (-1.0, -4.51, 0.118), (0.54, 0.83, 0.236),
          material("Wood support", (0.24, 0.13, 0.075)))
    bpy.ops.object.light_add(type="SPOT", location=(-1.0, -3.92, 0.45))
    lamp = bpy.context.object
    lamp.data.energy = 5800
    lamp.data.spot_size = math.radians(72)
    lamp.data.spot_blend = 0.6
    lamp.data.color = (1.0, 0.88, 0.63)
    lamp.data.shadow_soft_size = 0.018
    aim(lamp, (0.7, 4.3, 2.0))
    for second, energy in ((0, 0), (2.46, 0), (2.50, 5800)):
        lamp.data.energy = energy
        lamp.data.keyframe_insert("energy", frame=frame(second))

    puppy()
    child()
    for obj in scene.objects:
        obj.animation_data_clear()
    boy = bpy.data.objects["Child · planted stance"]
    boy.location = (-1.16, -4.19, 0)
    boy.rotation_euler.z = math.radians(96)
    pose("Child · gaze", "rotation_euler", [
        (0, (0, 0, 0)), (2.2, (28, 0, -9)), (2.6, (28, 0, -9)),
        (3.25, (0, 0, 17)), (15.9, (4, 0, 17)), (20.6, (2, 0, 26)),
    ])
    pose("Child · arm -1", "rotation_euler", [
        (0, (0, 0, 0)), (1.47, (0, 0, 0)), (2.22, (18, -28, 0)),
        (2.50, (7, -18, 0)), (2.75, (12, -28, 0)),
        (3.24, (0, 0, 0)), (21.8, (0, 0, 0)), (22.5, (35, -36, 12)),
        (24.8, (35, -36, 12)), (25.3, (0, 0, 0)),
    ])
    for old_tail in ("Tail base", "Tail tip"):
        bpy.data.objects.remove(bpy.data.objects[old_tail], do_unlink=True)
    tail = bpy.data.objects["Puppy · wag"]
    fur = bpy.data.materials["Puppy · biscuit"]
    ellipsoid("Tail sweep", tail, (0, 0.19, 0.07), (0.078, 0.235, 0.083), fur, (22, 0, 0))
    ellipsoid("Tapered tail end", tail, (0, 0.37, 0.19), (0.053, 0.135, 0.057), fur, (48, 0, 0))
    walk()
    pose("Puppy · gaze", "rotation_euler", [
        (0, (0, 0, 0)), (5.4, (0, 0, 0)), (6.3, (-22, 0, 24)),
        (6.65, (-22, 0, 24)), (6.9, (-43, 0, 18)), (7.55, (-43, 0, 18)),
        (8.35, (-18, 0, 20)), (11.65, (-16, 0, 5)), (16.2, (-10, 0, 26)),
        (20, (-10, 0, 26)), (21.25, (5, 0, -24)), (24, (5, 0, -24)),
        (25.1, (12, 3, -12)), (28.8, (-8, 0, 3)), (33.7, (-22, 0, 21)),
        (39, (-8, 10, 25)),
    ])
    for side in (-1, 1):
        pose(f"Puppy · ear {side}", "rotation_euler", [
            (0, (0, 0, 0)), (6.65, (0, 0, 0)), (6.9, (-16, -side * 117, 0)),
            (7.55, (-16, -side * 117, 0)), (8.35, (0, 0, 0)),
        ])
    pose("Puppy · leg -1 -1", "rotation_euler", [
        (0, (0, 0, 0)), (39, (0, 0, 0)), (39.55, (-64, 0, 0)),
        (40.1, (-48, 0, 0)), (40.6, (-70, 0, 0)), (41.15, (-46, 0, 0)),
        (41.7, (-65, 0, 0)), (42.35, (0, 0, 0)),
    ])
    pose("Puppy · wag", "rotation_euler", [(0, (0, 0, 0)), (38, (0, 0, 0))] + [
        (38.2 + 0.2 * index, (0, 0, (-1) ** index * 24)) for index in range(44)
    ])

    for start, name, position, target, lens in SHOTS:
        bpy.ops.object.camera_add(location=position)
        camera = bpy.context.object
        camera.name, camera.data.lens = name, lens
        aim(camera, target)
        mark = scene.timeline_markers.new(name, frame=frame(start))
        mark.camera = camera
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(output / "camera_animatic.blend"))


def main() -> None:
    """Save the editable scene to an existing or fresh output folder."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args(sys.argv[sys.argv.index("--") + 1:]).output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    build(output)


if __name__ == "__main__":
    main()

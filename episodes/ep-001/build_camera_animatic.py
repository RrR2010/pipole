"""Build the editable camera animatic for The Giant Dog in Blender."""

import argparse
import math
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "prototype-001" / "scenes" / "sc-010"))
from build_animatic import aim, child, ellipsoid, group, material, puppy

FPS = 24
DURATION = 66

SHOTS = (
    (0, "Set up the light", (7.7, -8.0, 5.9), (0.0, -0.1, 1.5), 35),
    (7, "The giant arrives", (6.2, -6.2, 3.4), (1.15, 1.25, 1.75), 29),
    (17, "Hold the proof", (8.0, -5.8, 4.3), (0.22, 0.5, 1.57), 27),
    (28, "Curiosity", (4.2, 2.2, 2.1), (-0.68, -0.16, 1.17), 39),
    (40, "Try again", (8.0, -5.8, 4.3), (0.22, 0.5, 1.57), 27),
    (55, "Two paws say hello", (5.4, -5.65, 3.35), (1.35, 1.6, 1.7), 28),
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


def build(output: Path) -> None:
    """Create one physical light and six camera setups for the scene."""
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
    ellipsoid("Housing", flashlight, (0, -0.40, 0), (0.16, 0.44, 0.16),
              material("Turquoise casing", (0.03, 0.35, 0.38)))
    ellipsoid("Lens", flashlight, (0, -0.13, 0), (0.17, 0.08, 0.17),
              material("Lens face", (0.92, 0.76, 0.39)))
    bpy.ops.object.light_add(type="SPOT", location=(-1.0, -3.92, 0.45))
    lamp = bpy.context.object
    lamp.data.energy = 5800
    lamp.data.spot_size = math.radians(72)
    lamp.data.spot_blend = 0.6
    lamp.data.color = (1.0, 0.88, 0.63)
    lamp.data.shadow_soft_size = 0.018
    aim(lamp, (0.7, 4.3, 2.0))
    for second, energy in ((0, 0), (3.5, 0), (3.55, 5800)):
        lamp.data.energy = energy
        lamp.data.keyframe_insert("energy", frame=frame(second))

    puppy()
    child()
    for obj in scene.objects:
        obj.animation_data_clear()
    bpy.data.objects["Child · planted stance"].location = (-2.1, -3.8, 0)
    bpy.data.objects["Child · planted stance"].rotation_euler.z = math.radians(103)

    pose("Puppy · travel", "location", [
        (0, (-2.3, -1.55, 0)), (5.7, (-2.3, -1.55, 0)),
        (6.6, (-1.35, -1.55, 0.20)), (7.0, (-0.3, -1.55, 0)),
        (18.0, (-0.3, -1.55, 0)), (18.7, (-0.3, -0.1, 0.30)),
        (19.35, (-0.3, 1.05, 0)), (43, (-0.3, 1.05, 0)),
        (44, (-0.3, -0.1, 0.30)), (44.65, (-0.3, -1.55, 0)),
    ])
    pose("Puppy · travel", "rotation_euler", [(0, (0, 0, 128))])
    pose("Puppy · gaze", "rotation_euler", [
        (0, (0, 0, 0)), (7.4, (0, 0, 0)), (8.3, (-22, 0, 24)),
        (9.0, (-22, 0, 24)), (9.3, (-44, 0, 18)), (10.1, (-44, 0, 18)),
        (20.1, (-11, 0, 26)), (27.5, (-11, 0, 26)), (28.6, (4, 0, -20)),
        (32.4, (4, 0, -20)), (33.3, (-16, 0, 26)), (44.0, (-27, 0, 24)),
        (49.0, (-16, 0, 35)), (55.0, (-16, 0, 35)), (55.7, (-8, 10, 25)),
    ])
    for side in (-1, 1):
        pose(f"Puppy · ear {side}", "rotation_euler", [
            (0, (0, 0, 0)), (9.0, (0, 0, 0)), (9.3, (-16, -side * 117, 0)),
            (10.1, (-16, -side * 117, 0)), (11.0, (0, 0, 0)),
        ])
    pose("Puppy · leg -1 -1", "rotation_euler", [
        (0, (0, 0, 0)), (57, (0, 0, 0)), (57.6, (-53, 0, 0)),
        (58.25, (-45, 0, 0)), (58.85, (-66, 0, 0)), (59.45, (-46, 0, 0)),
        (60.0, (-64, 0, 0)), (61.0, (0, 0, 0)),
    ])
    pose("Puppy · wag", "rotation_euler", [(0, (0, 0, 0)), (55, (0, 0, 0))] + [
        (55.2 + 0.2 * index, (0, 0, (-1) ** index * 28)) for index in range(53)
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

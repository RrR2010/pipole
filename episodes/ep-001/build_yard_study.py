"""Render a controlled shadow comparison and flashlight detail for the pilot yard."""

import argparse
import math
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "assets" / "props"))
sys.path.insert(0, str(HERE.parents[1] / "assets" / "environments"))
sys.path.insert(0, str(HERE.parent / "prototype-001" / "scenes" / "sc-010"))
from flashlight import build_flashlight
from flashlight_stand import build_flashlight_stand
from yard_projection_wall import build_yard_projection_wall
from yard_entry import build_yard_entry
from yard_patio import build_yard_patio
from yard_planter import build_yard_planter
from build_animatic import aim, child, ellipsoid, material, puppy
from build_camera_animatic import block

FLASHLIGHT_POS = (-1.0, -4.15, 0.55)
NEAR = (-0.3, -1.48, 0)
FAR = (-0.3, 1.35, 0)


def configure() -> bpy.types.Scene:
    """Build the dusk yard and preserve one unobstructed projection surface."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 40
    scene.cycles.sample_clamp_indirect = 2.0
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 2
    scene.render.resolution_x, scene.render.resolution_y = 960, 540
    scene.render.image_settings.file_format = "PNG"
    scene.world = bpy.data.worlds.new("Dusk blue")
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.08, 0.14, 0.31, 1)
    bg.inputs["Strength"].default_value = 0.14

    block("Yard ground", (0, 0, -0.22), (40, 40, 0.4),
          material("Lawn green", (0.14, 0.24, 0.15)))
    patio = build_yard_patio()
    patio.location.y = -0.15
    wall = build_yard_projection_wall()
    wall.location = (0.25, 4.32, 0)
    entry = build_yard_entry()
    entry.location = (-6.4, -1.1, 0)
    entry.rotation_euler.z = math.radians(90)
    step = material("Entry path terracotta", (0.42, 0.22, 0.15))
    for x in (-6.25, -5.95, -5.65):
        block("Entry stepping slab", (x, -1.10, -0.018), (0.25, 0.90, 0.052), step)
    for seed, (x, y, scale) in enumerate((
        (-4.62, 3.52, 1.12), (-3.69, 3.7, 0.75), (5.02, 3.47, 1.02),
        (5.61, 2.68, 0.71), (-5.69, -2.67, 0.86), (-5.77, 0.3, 1.0), (-6.55, 2.10, 1.25),
    )):
        planter = build_yard_planter(seed=seed)
        planter.location = (x, y, 0.008)
        planter.scale = (scale,) * 3
        planter.rotation_euler.z = math.radians(seed * 51)
    stand = build_flashlight_stand()
    stand.location = (-1.0, -4.15, 0)
    stand.rotation_euler.z = math.radians(-9)
    mount = bpy.data.objects[f"{stand.name}.FlashlightMount"]

    puppy()
    child()
    for obj in scene.objects:
        obj.animation_data_clear()
    bpy.data.objects["Child · planted stance"].location = (-1.75, -3.85, 0)
    bpy.data.objects["Child · planted stance"].rotation_euler.z = math.radians(84)
    bpy.data.objects["Child · gaze"].rotation_euler = (0.13, 0, 0.7)
    dog = bpy.data.objects["Puppy · travel"]
    dog.rotation_euler.z = math.radians(135)
    bpy.data.objects["Puppy · gaze"].rotation_euler = (-0.21, 0, 0.12)

    for name in ("Tail base", "Tail tip"):
        bpy.data.objects.remove(bpy.data.objects[name], do_unlink=True)
    tail = bpy.data.objects["Puppy · wag"]
    fur = bpy.data.materials["Puppy · biscuit"]
    ellipsoid("Tail sweep", tail, (0, 0.19, 0.07), (0.078, 0.235, 0.083), fur, (22, 0, 0))
    ellipsoid("Tapered tail end", tail, (0, 0.37, 0.19), (0.053, 0.135, 0.057), fur, (48, 0, 0))

    lamp = build_flashlight()
    lamp.root.parent = mount
    lamp.root.location = (0, 0, 0)
    bpy.context.view_layer.update()
    lamp.light.data.energy = 5200
    lamp.light.data.spot_size = math.radians(72)
    lamp.light.data.spot_blend = 0.45
    return scene


def render_study(output: Path) -> None:
    """Save an editable study and render matching shadow views, the entrance and the switch."""
    scene = configure()
    bpy.ops.object.camera_add(location=(8.3, -6.45, 4.55))
    camera = bpy.context.object
    camera.data.lens = 28
    aim(camera, (0.25, 0.3, 1.62))
    scene.camera = camera
    dog = bpy.data.objects["Puppy · travel"]
    dog.location = NEAR
    bpy.ops.wm.save_as_mainfile(filepath=str(output / "yard_study.blend"))
    for label, position in (("near", NEAR), ("far", FAR)):
        dog.location = position
        scene.render.filepath = str(output / f"{label}.png")
        bpy.ops.render.render(write_still=True)
    scene.render.filepath = str(output / "entry.png")
    camera.location = (0.3, 3.85, 3.05)
    camera.data.lens = 29
    aim(camera, (-5.36, -0.92, 1.05))
    bpy.ops.render.render(write_still=True)
    scene.render.filepath = str(output / "flashlight.png")
    camera.location = (0.65, -2.9, 1.68)
    camera.data.lens = 62
    aim(camera, FLASHLIGHT_POS)
    bpy.ops.object.light_add(type="AREA", location=(0.75, -3.5, 2.65))
    fill = bpy.context.object
    fill.data.energy, fill.data.shape, fill.data.size = 105, "DISK", 1.8
    aim(fill, FLASHLIGHT_POS)
    bpy.ops.render.render(write_still=True)


def main() -> None:
    """Render the study to an existing or fresh folder."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args(sys.argv[sys.argv.index("--") + 1:]).output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    render_study(output)


if __name__ == "__main__":
    main()

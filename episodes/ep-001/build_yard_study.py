"""Render a controlled shadow comparison and flashlight detail for the pilot yard."""

import argparse
import math
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "assets" / "props"))
sys.path.insert(0, str(HERE.parent / "prototype-001" / "scenes" / "sc-010"))
from flashlight import build_flashlight
from build_animatic import aim, child, ellipsoid, material, puppy
from build_camera_animatic import block

FLASHLIGHT_POS = (-1.0, -4.15, 0.55)
NEAR = (-0.3, -1.48, 0)
FAR = (-0.3, 1.35, 0)


def planter(name: str, x: float, y: float, pot: bpy.types.Material,
            leaves: list[bpy.types.Material]) -> None:
    """Add low rounded greenery outside the demonstration area."""
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.22, radius2=0.35,
                                   depth=0.48, location=(x, y, 0.24))
    base = bpy.context.object
    base.name = name
    base.data.materials.append(pot)
    for index in range(8):
        angle = math.tau * index / 8
        ellipsoid(f"{name} leaf {index}", base,
                  (0.16 * math.cos(angle), 0.14 * math.sin(angle), 0.38 + 0.06 * (index % 3)),
                  (0.13, 0.12, 0.24), leaves[index % len(leaves)],
                  (14 * math.sin(angle), 20 * math.cos(angle), 0))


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
    grout = material("Patio joints", (0.21, 0.12, 0.10))
    block("Terracotta patio", (0, -0.15, -0.065), (11, 9, 0.13), grout)
    tiles = [material(f"Tile {i}", rgb) for i, rgb in enumerate(
        ((0.36, 0.21, 0.17), (0.39, 0.23, 0.18), (0.34, 0.20, 0.17)))]
    for row in range(9):
        for col in range(11):
            block("Patio tile", (col - 5, row - 4.15, 0.002), (0.985, 0.985, 0.012),
                  tiles[(row * 7 + col * 11 + row * col) % len(tiles)])
    wall = material("Cream plaster", (0.69, 0.62, 0.49))
    wall.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.18
    block("Clear garden wall", (0.25, 4.54, 2.05), (12.0, 0.44, 4.1), wall)
    cap = material("Muted terracotta coping", (0.42, 0.235, 0.19))
    block("Wall coping", (0.25, 4.51, 4.12), (12.16, 0.56, 0.15), cap)
    pot = material("Clay planters", (0.36, 0.16, 0.10))
    leaves = [material("Sage leaves", (0.12, 0.35, 0.20)),
              material("Mint leaves", (0.20, 0.44, 0.22))]
    for x, y in ((-4.5, 3.55), (-3.6, 3.75), (4.95, 3.5), (5.4, 2.7)):
        planter("Edge planter", x, y, pot, leaves)
    support = material("Honey wood", (0.36, 0.20, 0.085))
    block("Low wooden stand", (-1.0, -4.15, 0.22), (0.72, 0.9, 0.44), support)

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
    lamp.root.location = FLASHLIGHT_POS
    bpy.context.view_layer.update()
    lamp.light.data.energy = 5200
    lamp.light.data.spot_size = math.radians(72)
    lamp.light.data.spot_blend = 0.45
    lamp.root.rotation_euler.z = math.radians(-9)
    lamp.root.rotation_euler.x = math.radians(10)
    return scene


def render_study(output: Path) -> None:
    """Save an editable study and render views with an identical wide camera."""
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

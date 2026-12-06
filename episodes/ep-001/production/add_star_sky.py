"""Add a procedural night sky to the EP-001 production scene."""

from pathlib import Path
import sys

import bpy


def add_star_sky(scene) -> None:
    """Set the camera background while retaining the original dusk light."""
    world = scene.world
    tree = world.node_tree
    if tree.nodes.get("Star sky · camera switch"):
        raise ValueError("The star sky is already installed.")
    output = next(node for node in tree.nodes if node.type == "OUTPUT_WORLD")
    original = output.inputs["Surface"].links[0].from_socket
    nodes, links = tree.nodes, tree.links

    def node(kind: str, name: str, x: int, y: int):
        item = nodes.new(kind)
        item.name = item.label = name
        item.location = (x, y)
        return item

    direction = node("ShaderNodeTexCoord", "Star sky · direction", -1050, 220)
    axis = node("ShaderNodeSeparateXYZ", "Star sky · elevation", -840, 220)
    links.new(direction.outputs["Normal"], axis.inputs[0])
    height = node("ShaderNodeMath", "Star sky · horizon", -650, 220)
    height.operation = "ABSOLUTE"
    links.new(axis.outputs["Z"], height.inputs[0])
    gradient = node("ShaderNodeValToRGB", "Star sky · dusk gradient", -450, 220)
    gradient.color_ramp.elements[0].color = (0.019, 0.037, 0.081, 1)
    gradient.color_ramp.elements[1].position = 0.63
    gradient.color_ramp.elements[1].color = (0.0038, 0.009, 0.034, 1)
    gradient.color_ramp.interpolation = "EASE"
    links.new(height.outputs[0], gradient.inputs["Fac"])

    stars = node("ShaderNodeTexVoronoi", "Star sky · scattered stars", -830, -60)
    stars.inputs["Scale"].default_value = 54
    links.new(direction.outputs["Normal"], stars.inputs["Vector"])
    glow = node("ShaderNodeValToRGB", "Star sky · star size and color", -460, -70)
    glow.color_ramp.elements[0].position = 0.019
    glow.color_ramp.elements[0].color = (0.58, 0.76, 1.12, 1)
    glow.color_ramp.elements[1].position = 0.091
    glow.color_ramp.elements[1].color = (0, 0, 0, 1)
    glow.color_ramp.interpolation = "EASE"
    links.new(stars.outputs["Distance"], glow.inputs["Fac"])
    combine = node("ShaderNodeMixRGB", "Star sky · stars over gradient", -120, 175)
    combine.blend_type = "ADD"
    combine.inputs[0].default_value = 1
    links.new(gradient.outputs["Color"], combine.inputs[1])
    links.new(glow.outputs["Color"], combine.inputs[2])
    sky = node("ShaderNodeBackground", "Star sky · background", 100, 175)
    links.new(combine.outputs["Color"], sky.inputs["Color"])
    ray = node("ShaderNodeLightPath", "Star sky · camera rays", 100, -30)
    switch = node("ShaderNodeMixShader", "Star sky · camera switch", 380, 175)
    links.new(ray.outputs["Is Camera Ray"], switch.inputs[0])
    links.new(original, switch.inputs[1])
    links.new(sky.outputs[0], switch.inputs[2])
    links.new(switch.outputs[0], output.inputs["Surface"])
    output.location = (620, 175)


def main() -> None:
    """Write a new .blend with the original characters and packed sequencer audio."""
    source = Path(bpy.data.filepath).resolve()
    output = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
    if output == source or output.exists():
        raise ValueError("Choose a new output .blend path.")
    add_star_sky(bpy.context.scene)
    bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)


if __name__ == "__main__":
    main()

"""Build an editable honey-wood flashlight stool and its fitted supports."""

import math

import bpy

Vec3 = tuple[float, float, float]
Point = tuple[float, float]


def _wood(name: str, color: Vec3) -> bpy.types.Material:
    """Add low-contrast directional grain to painted storybook wood."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = (*color, 1)
    nodes = mat.node_tree.nodes
    link = mat.node_tree.links.new
    shader = nodes["Principled BSDF"]
    shader.inputs["Roughness"].default_value = 0.66
    shader.inputs["Emission Color"].default_value = (*color, 1)
    shader.inputs["Emission Strength"].default_value = 0.17
    scale = nodes.new("ShaderNodeVectorMath")
    scale.operation = "MULTIPLY"
    scale.inputs[1].default_value = (13, 1.0, 4)
    link(nodes.new("ShaderNodeTexCoord").outputs["Object"], scale.inputs[0])
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 4
    noise.inputs["Detail"].default_value = 2
    noise.inputs["Distortion"].default_value = 0.35
    link(scale.outputs[0], noise.inputs["Vector"])
    palette = nodes.new("ShaderNodeValToRGB")
    for stop, gain in zip(palette.color_ramp.elements, (0.76, 1.16)):
        stop.color = (*(v * gain for v in color), 1)
    link(noise.outputs["Fac"], palette.inputs[0])
    link(palette.outputs[0], shader.inputs["Base Color"])
    return mat


def _panel(root: bpy.types.Object, label: str, outline: list[Point], depth: float,
           center: Vec3, material: bpy.types.Material, radius: float) -> bpy.types.Object:
    """Extrude a counterclockwise XZ outline and ease the exposed joinery."""
    name = f"{root.name}.{label}"
    n = len(outline)
    verts = [(x, y, z) for y in (-depth / 2, depth / 2) for x, z in outline]
    faces = [tuple(range(n)), tuple(reversed(range(n, n * 2)))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, n + i, n + j, j))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.parent = root
    obj.location = center
    mesh.materials.append(material)
    bevel = obj.modifiers.new("Eased joinery", "BEVEL")
    bevel.width, bevel.segments = radius, 4
    bevel.harden_normals = True
    obj.modifiers.new("Planar wood normals", "WEIGHTED_NORMAL")
    return obj


def build_flashlight_stand(name: str = "FlashlightStand") -> bpy.types.Object:
    """Build a 0.72 × 0.90 m stool with its origin at the floor center.

    Place at (-1, -4.15, 0) m with yaw -9° in EP-001. The direct child
    FlashlightMount carries (0, 0, 0.55) m and X pitch +10°. Parent the
    flashlight root to it with identity local transform (+Y is the beam).
    The deck is 0.400 m high. The two 0.096 m radius seats meet the grip
    ribs at local beam stations -0.147 and +0.097 m. At their midplanes the
    lowest contacts sit at floor heights 0.430 and 0.472 m respectively.
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    mount = bpy.data.objects.new(f"{root.name}.FlashlightMount", None)
    bpy.context.collection.objects.link(mount)
    mount.parent = root
    mount.location.z = 0.55
    mount.rotation_euler.x = math.radians(10)
    mount.empty_display_size = 0.09
    oak = _wood(f"{root.name}.Honey oak", (0.48, 0.245, 0.089))
    dark = _wood(f"{root.name}.Warm heartwood", (0.31, 0.139, 0.055))
    light = _wood(f"{root.name}.Cut oak", (0.53, 0.285, 0.12))
    # Each side panel is sawn from one plank with a curved opening below.
    arch = [(0.22 * math.cos(t * math.pi / 16), 0.134 * math.sin(t * math.pi / 16))
            for t in range(16, -1, -1)]
    side = [(-0.39, 0), *arch, (0.39, 0), (0.355, 0.342), (-0.355, 0.342)]
    for x in (-0.251, 0.251):
        panel = _panel(root, "Arched trestle", side, 0.078, (x, 0, 0), dark, 0.017)
        panel.rotation_euler.z = math.pi / 2
    apron = [(-0.27, 0.225), (0.27, 0.225), (0.27, 0.337), (-0.27, 0.337)]
    for y in (-0.293, 0.293):
        _panel(root, "End apron", apron, 0.066, (0, y, 0), oak, 0.013)
    plug = [(0.017 * math.cos(i * math.tau / 24), 0.017 * math.sin(i * math.tau / 24))
            for i in range(24)]
    for x in (-0.29, 0.29):
        for y in (-0.293, 0.293):
            peg = _panel(root, "End-grain dowel", plug, 0.006, (x, y, 0.28), light, 0.002)
            peg.rotation_euler.z = math.pi / 2
    for x, mat in ((-0.18, oak), (0.18, light)):
        board = [(-0.179, 0.325), (0.179, 0.325), (0.179, 0.4), (-0.179, 0.4)]
        _panel(root, "Seat board", board, 0.9, (x, 0, 0), mat, 0.023)
    # Sample the same 48-sided circle as the flashlight's rubber grip ribs.
    seat = [(0.096 * math.sin(i * math.pi / 24), -0.096 * math.cos(i * math.pi / 24))
            for i in range(6, -7, -1)]
    pitch = mount.rotation_euler.x
    for label, station in (("Rear", -0.147), ("Front", 0.097)):
        y, z = station * math.cos(pitch), 0.55 + station * math.sin(pitch)
        outline = [(-0.112, (0.377 - z) / math.cos(pitch)),
                   (0.112, (0.377 - z) / math.cos(pitch)), (0.10, -0.065),
                   *seat, (-0.10, -0.065)]
        saddle = _panel(root, f"{label} grip saddle", outline, 0.047,
                        (0, y, z), dark, 0.003)
        saddle.rotation_euler.x = pitch
    return root

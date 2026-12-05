"""Generate the Pipolê yard's matte plaster wall in Blender 4.3.2."""

import bpy

Vec3 = tuple[float, float, float]


def _surface(name: str, color: Vec3, fill: float) -> bpy.types.Material:
    """Match the matte dusk study and retain a little bounce in the shadow."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = (*color, 1.0)
    shader = mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Roughness"].default_value = 0.92
    shader.inputs["Specular IOR Level"].default_value = 0.12
    shader.inputs["Emission Color"].default_value = mat.diffuse_color
    shader.inputs["Emission Strength"].default_value = fill
    return mat


def _section(root: bpy.types.Object, label: str, span: tuple[float, float],
             profile: list[tuple[float, float]], mat: bpy.types.Material,
             radius: float) -> None:
    """Extrude a counterclockwise YZ cross section along the length of the wall."""
    count = len(profile)
    vertices = [(x, y, z) for x in span for y, z in profile]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    for i in range(count):
        j = (i + 1) % count
        faces.append((i, j, count + j, count + i))
    name = f"{root.name}.{label}"
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.parent = root
    mesh.materials.append(mat)
    bevel = obj.modifiers.new("Hand-rounded edges", "BEVEL")
    bevel.width, bevel.segments = radius, 4
    bevel.harden_normals = True
    obj.modifiers.new("Planar plaster normals", "WEIGHTED_NORMAL")


def build_yard_projection_wall(name: str = "YardProjectionWall") -> bpy.types.Object:
    """Build the 12 m wall with its root centered on the front floor line.

    Place the root at (0.25, 4.32, 0) for EP-001. Its direct ProjectionCenter
    child sits at (0, 0, 2.05) m, identity rotation, with local -Y facing out.
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    anchor = bpy.data.objects.new(f"{root.name}.ProjectionCenter", None)
    bpy.context.collection.objects.link(anchor)
    anchor.parent = root
    anchor.location.z = 2.05
    anchor.empty_display_type = "ARROWS"
    anchor.empty_display_size = 0.25
    plaster = _surface(f"{root.name}.Warm limewash", (0.69, 0.62, 0.49), 0.18)
    trim = _surface(f"{root.name}.Sanded render", (0.61, 0.52, 0.395), 0.15)
    mortar = _surface(f"{root.name}.Coping mortar", (0.29, 0.175, 0.126), 0.13)
    tiles = [_surface(f"{root.name}.Fired clay {i + 1}", color, 0.18)
             for i, color in enumerate(((0.46, 0.25, 0.18), (0.44, 0.226, 0.162),
                                        (0.48, 0.263, 0.19)))]
    _section(root, "Projection plaster", (-6, 6),
             [(0, 0), (0.44, 0), (0.44, 4.10), (0, 4.10)], plaster, 0.035)
    for center in (-5.77, 5.77):
        span = (center - 0.215, center + 0.215)
        _section(root, "Garden pier", span, [(-0.077, 0), (0.48, 0),
                 (0.48, 4.08), (-0.077, 4.08)], plaster, 0.045)
        _section(root, "Pier foot", (span[0] - 0.021, span[1] + 0.021),
                 [(-0.103, 0), (0.506, 0), (0.506, 0.34), (-0.103, 0.34)], trim, 0.028)
    _section(root, "Mortar reveal", (-6.045, 6.045),
             [(-0.064, 4.025), (0.503, 4.025), (0.503, 4.135), (-0.064, 4.135)],
             mortar, 0.020)
    # A shallow double pitch gives each cast coping tile a softened crown.
    cap = [(-0.10, 4.078), (0.54, 4.078), (0.54, 4.156),
           (0.25, 4.203), (0.19, 4.203), (-0.10, 4.156)]
    pitch = 12.16 / 14
    for i in range(14):
        start = -6.08 + i * pitch
        _section(root, f"Coping tile {i + 1:02}", (start + 0.003, start + pitch - 0.003),
                 cap, tiles[(2 * i + i // 3) % 3], 0.015)
    return root

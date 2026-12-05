"""Generate softly pillowed, individually fired terracotta pavers in Blender."""

import math
import random

import bpy


def _surface(name: str, color: tuple[float, float, float],
             variation: float) -> bpy.types.Material:
    """Build matte iron-rich clay with broad pigment clouds and fine tooth."""
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    link = mat.node_tree.links.new
    shader = nodes["Principled BSDF"]
    shader.inputs["Roughness"].default_value = 0.91
    shader.inputs["Emission Color"].default_value = mat.diffuse_color
    shader.inputs["Emission Strength"].default_value = 0.21
    shader.inputs["Specular IOR Level"].default_value = 0.17
    uv = nodes.new("ShaderNodeTexCoord").outputs["Object"]
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 6.0
    noise.inputs["Detail"].default_value = 3.0
    link(uv, noise.inputs["Vector"])
    palette = nodes.new("ShaderNodeValToRGB")
    for stop, gain in zip(palette.color_ramp.elements, (1 - variation, 1 + variation)):
        stop.color = (*(v * gain for v in color), 1)
    link(noise.outputs["Fac"], palette.inputs[0])
    link(palette.outputs[0], shader.inputs["Base Color"])
    grain = nodes.new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = 145
    link(uv, grain.inputs["Vector"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.0014
    bump.inputs["Strength"].default_value = 0.19
    link(grain.outputs["Fac"], bump.inputs["Height"])
    link(bump.outputs["Normal"], shader.inputs["Normal"])
    return mat


def build_yard_patio(name: str = "YardPatio") -> bpy.types.Object:
    """Build an 11 × 9 m patio, centered at grade with walking surface Z +0.008 m.

    Set the EP-001 root to (0, -0.15, 0). Tile faces are flat. Only the outer
    8 mm of each biscuit rolls down into the joint.
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    mats = [_surface(f"{root.name}.Clay {i + 1}", rgb, 0.30) for i, rgb in enumerate(
        ((0.46, 0.209, 0.119), (0.42, 0.169, 0.098), (0.49, 0.221, 0.13),
         (0.40, 0.174, 0.111), (0.45, 0.189, 0.114), (0.47, 0.195, 0.133)))]
    mats.append(_surface(f"{root.name}.Earth mortar", (0.25, 0.135, 0.095), 0.11))
    verts = [(x, y, z) for z in (-0.13, -0.007) for x, y in
             ((-5.5, -4.5), (5.5, -4.5), (5.5, 4.5), (-5.5, 4.5))]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
             (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    indices = [len(mats) - 1] * len(faces)
    rng = random.Random(27)
    cols, rows = 18, 15
    dx, dy = 11 / cols, 9 / rows
    for row in range(rows):
        for col in range(cols):
            x = -5.5 + dx * (col + 0.5) + rng.uniform(-0.0015, 0.0015)
            y = -4.5 + dy * (row + 0.5) + rng.uniform(-0.0015, 0.0015)
            radii = [rng.uniform(0.019, 0.032) for _ in range(4)]
            index = rng.randrange(len(mats) - 1)
            start, n = len(verts), 20
            for inset, z in ((0.003, -0.009), (0.003, 0.0), (0.005, 0.005), (0.011, 0.008)):
                for corner, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
                    radius = radii[corner]
                    cx, cy = sx * (dx / 2 - radius), sy * (dy / 2 - radius)
                    for step in range(5):
                        a = (corner + step / 4) * math.pi / 2
                        verts.append((x + cx + (radius - inset) * math.cos(a),
                                      y + cy + (radius - inset) * math.sin(a), z))
            for ring in range(3):
                for i in range(n):
                    j = (i + 1) % n
                    k = start + n * ring
                    faces.append((k + i, k + j, k + n + j, k + n + i))
            faces.append(tuple(range(start + n * 3, start + n * 4)))
            faces.append(tuple(reversed(range(start, start + n))))
            indices.extend([index] * (3 * n + 2))
    mesh = bpy.data.meshes.new(f"{root.name}.Paving")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    for mat in mats:
        mesh.materials.append(mat)
    for polygon, index in zip(mesh.polygons, indices):
        polygon.material_index = index
    obj = bpy.data.objects.new(mesh.name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.parent = root
    return root

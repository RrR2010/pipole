"""Generate a wheel-thrown garden pot and a deterministic broad-leaf rosette."""

import math
import random

import bpy
from mathutils import Vector

Color = tuple[float, float, float]


def _material(name: str, color: Color, clay: bool = False) -> bpy.types.Material:
    """Create a softly colored matte surface with light variation on the clay."""
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    shader = nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Emission Color"].default_value = mat.diffuse_color
    shader.inputs["Emission Strength"].default_value = 0.22
    shader.inputs["Roughness"].default_value = 0.89 if clay else 0.71
    shader.inputs["Specular IOR Level"].default_value = 0.19
    if clay:
        noise = nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 51
        ramp = nodes.new("ShaderNodeValToRGB")
        for stop, gain in zip(ramp.color_ramp.elements, (0.86, 1.08)):
            stop.color = (*(v * gain for v in color), 1)
        link = mat.node_tree.links.new
        link(noise.outputs["Fac"], ramp.inputs[0])
        link(ramp.outputs[0], shader.inputs["Base Color"])
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.13
        bump.inputs["Distance"].default_value = 0.0015
        link(noise.outputs["Fac"], bump.inputs["Height"])
        link(bump.outputs["Normal"], shader.inputs["Normal"])
    return mat


def _mesh(root: bpy.types.Object, label: str, vertices: list,
          faces: list, materials: list[bpy.types.Material]) -> bpy.types.Mesh:
    """Link an independently editable smooth mesh to its planter root."""
    name = f"{root.name}.{label}"
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], faces)
    data.update()
    for mat in materials:
        data.materials.append(mat)
    for polygon in data.polygons:
        polygon.use_smooth = True
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.parent = root
    return data


def _lathe(root: bpy.types.Object, label: str, profile: list[tuple[float, float]],
           mat: bpy.types.Material) -> None:
    """Throw a closed vessel or soil surface around the local vertical axis."""
    n = 48
    vertices = [(r * math.cos(i * math.tau / n), r * math.sin(i * math.tau / n), z)
                for r, z in profile for i in range(n)]
    faces = [tuple(reversed(range(n)))]
    for j in range(len(profile) - 1):
        for i in range(n):
            k = j * n
            nxt = (i + 1) % n
            faces.append((k + i, k + nxt, k + n + nxt, k + n + i))
    faces.append(tuple(range(len(vertices) - n, len(vertices))))
    _mesh(root, label, vertices, faces, [mat])


def _leaf(root: bpy.types.Object, label: str, angle: float, reach: float,
          rise: float, bend: float, width: float, twist: float, base: float,
          mat: bpy.types.Material, vein: bpy.types.Material) -> None:
    """Sweep a plump tapered blade along a bent axis with a sculpted midrib."""
    radial = Vector((math.cos(angle), math.sin(angle), 0))
    side = Vector((-radial.y, radial.x, 0))
    up = Vector((0, 0, 1))
    # A narrow pair of samples brackets the top midrib along the leaf.
    angles = [i * math.pi / 8 for i in range(16) if i != 4]
    angles = sorted(angles + [math.pi / 2 - 0.030, math.pi / 2, math.pi / 2 + 0.030])
    n, rows = len(angles), 14
    vertices, faces, ribs = [], [], []
    for j in range(rows + 1):
        t = j / rows
        center = (radial * (0.07 + reach * t) + side * (0.043 * math.sin(t * math.pi))
                  + up * (base + rise * t + bend * math.sin(t * math.pi)))
        tangent = (radial * reach + up * (rise + bend * math.pi * math.cos(t * math.pi))
                   + side * (0.043 * math.pi * math.cos(t * math.pi))).normalized()
        normal = tangent.cross(side).normalized()
        across = normal.cross(tangent).normalized()
        a = twist * t
        cross = across * math.cos(a) + normal * math.sin(a)
        outward = normal * math.cos(a) - across * math.sin(a)
        radius = width * max(0.018, math.sin(t * math.pi) ** 0.60) * (0.71 + 0.48 * t)
        for theta in angles:
            w, h = math.cos(theta), math.sin(theta)
            thickness = radius * (0.31 * h + 0.055 * max(0, h) ** 15)
            vertices.append(tuple(center + cross * radius * w + outward * thickness))
    faces.append(tuple(reversed(range(n))))
    for j in range(rows):
        for i, theta in enumerate(angles):
            k, m = j * n + i, j * n + (i + 1) % n
            if abs(theta - math.pi / 2 + 0.015) < 0.016 and 1 <= j < rows - 2:
                ribs.append(len(faces))
            faces.append((k, m, m + n, k + n))
    faces.append(tuple(range(rows * n, (rows + 1) * n)))
    mesh = _mesh(root, label, vertices, faces, [mat, vein])
    for idx in ribs:
        mesh.polygons[idx].material_index = 1


def build_yard_planter(name: str = "YardPlanter", seed: int = 0) -> bpy.types.Object:
    """Build at floor center with seeded glaze, profile, leaf curl and leaf spacing.

    Diameter at the lip is roughly 0.70 m. Leave about 0.75 m around the
    center for the outer blades; scale the root uniformly to dress a group.
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    rng = random.Random(seed)
    colors = ((0.49, 0.194, 0.092), (0.62, 0.386, 0.222), (0.41, 0.151, 0.078))
    clay = _material(f"{root.name}.Unglazed earthenware", colors[seed % 3], True)
    soil = _material(f"{root.name}.Potting earth", (0.098, 0.061, 0.036))
    greens = [_material(f"{root.name}.Leaf {i}", rgb) for i, rgb in enumerate(
        ((0.15, 0.259, 0.092), (0.105, 0.223, 0.077), (0.21, 0.312, 0.107),
         (0.135, 0.281, 0.128), (0.184, 0.286, 0.095)))]
    vein = _material(f"{root.name}.Leaf midrib", (0.171, 0.25, 0.091))
    height = rng.uniform(0.55, 0.65)
    profile = [(0.170, 0), (0.199, 0.004), (0.220, 0.030), (0.252, 0.10),
               (0.297, 0.26), (0.328, 0.53), (0.348, 0.80), (0.345, 0.93),
               (0.348, 0.965), (0.344, 0.991), (0.336, 1), (0.309, 0.998),
               (0.303, 0.984), (0.303, 0.90), (0.301, 0.855)]
    _lathe(root, "Rounded pot", [(r, z * height) for r, z in profile], clay)
    _lathe(root, "Soil", [(0.302, height * 0.87), (0.303, height * 0.924),
                           (0.26, height * 0.938), (0.08, height * 0.958)], soil)
    phase = rng.random() * math.tau
    for layer, (count, reach, rise, bend, width) in enumerate(
            ((8, 0.51, 0.20, 0.19, 0.15), (6, 0.38, 0.38, 0.13, 0.145),
             (4, 0.19, 0.52, 0.068, 0.118))):
        for i in range(count):
            angle = phase + (i + layer * 0.46 + rng.uniform(-0.14, 0.14)) * math.tau / count
            _leaf(root, f"Leaf {layer + 1}.{i + 1}", angle, reach * rng.uniform(0.83, 1.16),
                  rise * rng.uniform(0.77, 1.18), bend * rng.uniform(0.84, 1.19),
                  width * rng.uniform(0.9, 1.16), rng.uniform(-0.35, 0.35),
                  height * 0.92, rng.choice(greens), vein)
    return root

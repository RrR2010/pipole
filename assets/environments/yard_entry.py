"""Build a hinged, painted garden gate between low plaster fence wings."""

import math

import bpy

Vec3 = tuple[float, float, float]


def _material(name: str, rgb: Vec3, roughness: float = 0.8) -> bpy.types.Material:
    """Create matte painted wood, plaster, clay or darkened hardware."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = (*rgb, 1)
    shader = mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Emission Color"].default_value = mat.diffuse_color
    shader.inputs["Emission Strength"].default_value = 0.22
    return mat


def _part(root: bpy.types.Object, label: str, outline: list[tuple[float, float]],
          y: float, depth: float, mat: bpy.types.Material, radius: float) -> bpy.types.Object:
    """Extrude a counterclockwise XZ profile in its parent's coordinate system."""
    name = f"{root.name}.{label}"
    n = len(outline)
    vertices = [(x, v, z) for v in (y - depth / 2, y + depth / 2) for x, z in outline]
    faces = [tuple(range(n)), tuple(reversed(range(n, 2 * n)))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, n + i, n + j, j))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(mat)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.parent = root
    bevel = obj.modifiers.new("Rounded corners", "BEVEL")
    bevel.width, bevel.segments = radius, 3
    bevel.harden_normals = True
    obj.modifiers.new("Board normals", "WEIGHTED_NORMAL")
    return obj


def _rect(x1: float, x2: float, z1: float, z2: float) -> list[tuple[float, float]]:
    """Return a board outline."""
    return [(x1, z1), (x2, z1), (x2, z2), (x1, z2)]


def _stud(root: bpy.types.Object, label: str, center: Vec3, radius: float,
          depth: float, mat: bpy.types.Material, vertical: bool = False) -> None:
    """Turn a rounded hinge knuckle or a rivet with its domed end exposed."""
    x, y, z = center
    circle = [(radius * math.cos(i * math.tau / 20), radius * math.sin(i * math.tau / 20))
              for i in range(20)]
    obj = _part(root, label, circle, 0, depth, mat, min(0.013, radius / 3))
    obj.location = (x, y, z)
    if vertical:
        obj.rotation_euler.x = math.pi / 2


def build_yard_entry(name: str = "YardEntry") -> bpy.types.Object:
    """Build a 6.2 m entry at grade, showing its braced front toward -Y.

    PathCenter marks the 1.54 m clear masonry opening. GateHinge is the
    independent left-hand pivot at (-0.775, -0.111, 0) m; rotate it about Z.
    Open toward the yard with negative angles, from 0° to -90°.
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    control = bpy.data.objects.new(f"{root.name}.GateHinge", None)
    path = bpy.data.objects.new(f"{root.name}.PathCenter", None)
    for empty in (control, path):
        bpy.context.collection.objects.link(empty)
        empty.parent = root
        empty.empty_display_type = "ARROWS"
        empty.empty_display_size = 0.14
    control.location = (-0.775, -0.111, 0)
    plaster = _material(f"{root.name}.Sandy render", (0.58, 0.47, 0.34))
    coping = _material(f"{root.name}.Clay cap", (0.435, 0.204, 0.136))
    boards = [_material(f"{root.name}.Sage wash {i}", color) for i, color in enumerate(
        ((0.112, 0.252, 0.209), (0.119, 0.266, 0.216), (0.137, 0.278, 0.222)))]
    rails = _material(f"{root.name}.Deep teal braces", (0.093, 0.208, 0.168))
    iron = _material(f"{root.name}.Brown iron", (0.13, 0.094, 0.071), 0.54)
    brass = _material(f"{root.name}.Aged bronze", (0.285, 0.20, 0.104), 0.42)
    for side in (-1, 1):
        start, end = sorted((side * 1.0, side * 3.1))
        center = side * 0.94
        _part(root, "Rendered wing", _rect(start, end, 0, 1.31), 0.15, 0.245, plaster, 0.034)
        for i in range(4):
            a = start + (end - start) * i / 4
            b = start + (end - start) * (i + 1) / 4
            _part(root, "Wing coping", _rect(a + 0.002, b - 0.002, 1.275, 1.377),
                  0.15, 0.30, coping, 0.019)
        _part(root, "Gatepost", _rect(center - 0.17, center + 0.17, 0, 1.76),
              0.075, 0.36, plaster, 0.031)
        _part(root, "Pier cap", _rect(center - 0.208, center + 0.208, 1.695, 1.81),
              0.075, 0.432, coping, 0.033)
    # Crown the planks as a group; each top retains a small planed shoulder.
    for i in range(6):
        left, right = 0.031 + i * 0.25, 0.031 + i * 0.25 + 0.244
        def crown(x: float) -> float:
            """Sample the shallow round head across the opening."""
            return 1.84 - 0.23 * ((x - 0.775) / 0.75) ** 2
        outline = [(left, 0.044), (right, 0.044), (right, crown(right) - 0.029),
                   (right - 0.032, crown(right - 0.032)),
                   (left + 0.032, crown(left + 0.032)), (left, crown(left) - 0.029)]
        _part(control, f"Gate plank {i + 1}", outline, 0.115, 0.086, boards[i % 3], 0.014)
    _part(control, "Diagonal brace", [(0.086, 0.29), (0.275, 0.29),
          (1.455, 1.34), (1.266, 1.34)], 0.050, 0.055, rails, 0.015)
    for z in (0.265, 1.365):
        _part(control, "Cross rail", _rect(0.03, 1.522, z - 0.074, z + 0.074),
              0.031, 0.081, rails, 0.021)
        _part(control, "Tapered hinge strap", [(0, z - 0.041), (0.247, z - 0.032),
              (0.29, z), (0.247, z + 0.032), (0, z + 0.041)], -0.025, 0.030, iron, 0.009)
        _stud(control, "Strap pin", (0.213, -0.044, z), 0.017, 0.015, brass)
        _stud(control, "Hinge barrel", (0, 0, z), 0.034, 0.095, iron, True)
        for dz in (-0.078, 0.078):
            _stud(root, "Fixed pintle", (-0.775, -0.111, z + dz), 0.031, 0.053, iron, True)
        _part(root, "Fixed hinge leaf", _rect(-0.909, -0.777, z - 0.09, z + 0.09),
              -0.100, 0.028, iron, 0.013)
        _stud(control, "Rail peg", (1.44, -0.014, z), 0.022, 0.018, brass)
    _part(control, "Latch escutcheon", _rect(1.343, 1.487, 0.78, 0.99),
          0.052, 0.052, iron, 0.018)
    _stud(control, "Latch boss", (1.414, 0.012, 0.92), 0.04, 0.066, brass)
    _part(control, "Thumb latch", _rect(1.311, 1.443, 0.899, 0.939),
          -0.022, 0.035, brass, 0.012)
    return root

"""Build an editable cartoon flashlight for the Pipolê prop library."""

import math
from dataclasses import dataclass

import bpy


DEFAULT_POWER = 62.0
BUTTON_TRAVEL = 0.009
Vector3 = tuple[float, float, float]
Profile = tuple[tuple[float, float], ...]


@dataclass
class Flashlight:
    """Expose the prop root, controls, and attachment points to the caller."""

    root: bpy.types.Object
    button: bpy.types.Object
    light: bpy.types.Object
    lens_material: bpy.types.Material
    grip_contact: bpy.types.Object
    button_contact: bpy.types.Object
    beam_origin: bpy.types.Object


def _surface(
    name: str,
    color: Vector3,
    roughness: float,
    *,
    metallic: float = 0,
    emission: float = 0,
) -> bpy.types.Material:
    """Create a self-contained surface with an editable Principled shader."""
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1.0)
    material.use_nodes = True
    material.roughness = roughness
    material.metallic = metallic
    surface = material.node_tree.nodes["Principled BSDF"]
    surface.inputs["Base Color"].default_value = (*color, 1.0)
    surface.inputs["Roughness"].default_value = roughness
    surface.inputs["Metallic"].default_value = metallic
    surface.inputs["Emission Color"].default_value = (*color, 1.0)
    surface.inputs["Emission Strength"].default_value = emission
    return material


def _instance(
    name: str,
    data: bpy.types.ID | None,
    parent: bpy.types.Object | None = None,
    location: Vector3 = (0, 0, 0),
) -> bpy.types.Object:
    """Link an object to the active collection and position it in parent space."""
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.parent = parent
    obj.location = location
    if data is None:
        obj.empty_display_size = 0.035
    return obj


def _lathe(
    name: str,
    root: bpy.types.Object,
    rings: Profile,
    material: bpy.types.Material,
) -> bpy.types.Object:
    """Make a bevel-profile shell around the longitudinal Y axis."""
    segments = 48
    vertices = [
        (radius * math.cos(angle), y, radius * math.sin(angle))
        for y, radius in rings
        for angle in (2 * math.pi * step / segments for step in range(segments))
    ]
    faces = []
    for ring in range(len(rings) - 1):
        start = ring * segments
        following = start + segments
        for index in range(segments):
            next_index = (index + 1) % segments
            faces.append((start + index, following + index, following + next_index, start + next_index))
    mesh = bpy.data.meshes.new(name)
    last = (len(rings) - 1) * segments
    faces.extend((tuple(range(segments)), tuple(reversed(range(last, last + segments)))))
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material)
    for polygon in mesh.polygons:
        polygon.use_smooth = len(polygon.vertices) == 4
    return _instance(name, mesh, root)


def _rounded_box(
    name: str,
    root: bpy.types.Object,
    center: Vector3,
    half_extent: Vector3,
    radius: float,
    material: bpy.types.Material,
) -> bpy.types.Object:
    """Create a bevelled box for the switch and switch surround."""
    x, y, z = half_extent
    vertices = [
        (-x, -y, -z), (+x, -y, -z), (+x, +y, -z), (-x, +y, -z),
        (-x, -y, +z), (+x, -y, +z), (+x, +y, +z), (-x, +y, +z),
    ]
    faces = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4),
             (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material)
    box = _instance(name, mesh, root, center)
    bevel = box.modifiers.new("Molded edges", "BEVEL")
    bevel.width = radius
    bevel.segments = 4
    bevel.harden_normals = True
    return box


def build_flashlight(name: str = "Flashlight") -> Flashlight:
    """Build a 0.69 m prop at the origin, with forward +Y and up +Z.

    The root is centered in the grip. Animate the button along its local -Z
    axis by BUTTON_TRAVEL. Keyframe the spotlight energy and the lens shader
    emission separately when the flashlight switches on or off.
    """
    root = _instance(name, None)
    prefix = root.name
    shell = _surface(f"{prefix}.Ocean enamel", (0.025, 0.29, 0.29), 0.36)
    rubber = _surface(f"{prefix}.Deep teal rubber", (0.012, 0.062, 0.065), 0.72)
    grip_ribs = _surface(f"{prefix}.Rubber rib edges", (0.024, 0.105, 0.107), 0.67)
    accent = _surface(f"{prefix}.Tangerine switch and bezel", (0.92, 0.22, 0.038), 0.34)
    inset = _surface(f"{prefix}.Reflector", (0.36, 0.40, 0.43), 0.26, metallic=0.58)
    lens = _surface(f"{prefix}.Warm optical glass", (0.95, 0.71, 0.32), 0.24, emission=0.85)

    _lathe(f"{prefix}.Housing", root, (
        (-0.329, 0.066), (-0.325, 0.077), (-0.315, 0.085), (-0.283, 0.087),
        (-0.267, 0.082), (-0.22, 0.081), (0.103, 0.082), (0.142, 0.087),
        (0.176, 0.097), (0.233, 0.127), (0.261, 0.136),
        (0.284, 0.137), (0.297, 0.133), (0.303, 0.119),
    ), shell)
    _lathe(f"{prefix}.Grip", root, (
        (-0.219, 0.083), (-0.211, 0.088), (-0.193, 0.091),
        (-0.155, 0.090), (0.073, 0.090), (0.106, 0.092),
        (0.126, 0.090), (0.139, 0.087),
    ), rubber)
    for index, y in enumerate((-0.183, -0.147, -0.111, -0.075, 0.097), 1):
        _lathe(f"{prefix}.Grip rib {index}", root, (
            (y - 0.009, 0.088), (y - 0.006, 0.096), (y + 0.006, 0.096),
            (y + 0.009, 0.088),
        ), grip_ribs)
    _lathe(f"{prefix}.Tail trim", root, (
        (-0.31, 0.083), (-0.308, 0.087), (-0.303, 0.089),
        (-0.286, 0.089), (-0.282, 0.086), (-0.28, 0.082),
    ), accent)
    _lathe(f"{prefix}.Front bumper", root, (
        (0.272, 0.133), (0.277, 0.142), (0.287, 0.148),
        (0.327, 0.148), (0.344, 0.141), (0.349, 0.132),
    ), accent)
    _lathe(f"{prefix}.Lens gasket", root, (
        (0.343, 0.132), (0.346, 0.135), (0.351, 0.131),
        (0.352, 0.117), (0.351, 0.111),
    ), rubber)
    _lathe(f"{prefix}.Reflector rim", root, (
        (0.350, 0.110), (0.352, 0.113), (0.354, 0.114), (0.355, 0.103),
    ), inset)
    _lathe(f"{prefix}.Optic", root, (
        (0.353, 0.101), (0.356, 0.098), (0.358, 0.081),
        (0.360, 0.050), (0.361, 0.015),
    ), lens)

    plate = (0, 0.028, 0.088)
    _rounded_box(f"{prefix}.Switch surround", root, plate, (0.049, 0.061, 0.014), 0.011, rubber)
    button = _rounded_box(
        f"{prefix}.Button", root, (0, plate[1], 0.105),
        (0.035, 0.046, 0.013), 0.010, accent,
    )
    _rounded_box(
        f"{prefix}.Switch index", button, (0, 0.010, 0.013),
        (0.010, 0.004, 0.0017), 0.0016, rubber,
    )

    grip_contact = _instance(f"{prefix}.Grip contact", None, root, (0, -0.045, 0))
    button_contact = _instance(f"{prefix}.Button contact", None, button, (0, 0, 0.013))
    beam_origin = _instance(f"{prefix}.Beam origin", None, root, (0, 0.369, 0))
    spot = bpy.data.lights.new(f"{prefix}.Warm beam", "SPOT")
    spot.energy = DEFAULT_POWER
    spot.color = (1.0, 0.79, 0.52)
    spot.spot_size = math.radians(42)
    spot.spot_blend = 0.40
    spot.shadow_soft_size = 0.015
    light = _instance(f"{prefix}.Light", spot, beam_origin)
    light.rotation_euler.x = math.pi / 2
    return Flashlight(root, button, light, lens, grip_contact, button_contact, beam_origin)

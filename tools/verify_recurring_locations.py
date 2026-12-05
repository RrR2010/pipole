"""Headless smoke checks for a generated Pipole location."""
import sys
import bpy
from mathutils import Vector


scene = bpy.context.scene
objects = scene.objects
mode = sys.argv[sys.argv.index("--") + 1]
assert not bpy.data.libraries, "Scene must be independent"
assert not [image for image in bpy.data.images if image.source == "FILE"
            and image.filepath and not image.packed_file], "Unexpected external texture"
if mode == "yard":
    assert (scene.frame_start, scene.frame_end, scene.render.fps) == (1, 216, 12)
    assert len([marker for marker in scene.timeline_markers if marker.camera]) == 5
    assert len([obj for obj in objects if obj.type == "CAMERA" and obj.name.startswith("Art |")]) == 2
    assert "YardEntry.GateHinge" in objects
    for name, p in (("YardProjectionWall", (.25, 4.32, 0)), ("YardPatio", (0, -.15, 0)),
                    ("YardEntry", (-6.4, -1.1, 0))):
        assert (objects[name].location - Vector(p)).length < 1e-5, name
    for prefix in ("Window box body", "Toy chest lid hinge pin", "Bin shape badge",
                   "Tomato calyx", "Seed envelopes"):
        assert any(obj.name.startswith(prefix) for obj in objects), prefix
    for frame in (1, 42, 82, 132, 188):
        scene.frame_set(frame)
        assert not scene.camera.name.startswith("Art |"), frame
elif mode == "playroom":
    assert scene.camera.name == "01-vista-geral"
    assert len([obj for obj in objects if obj.type == "CAMERA"]) == 5
    for name in ("Bed mattress", "Toy library colored backing", "Maple crafting surface",
                 "Theater bottom", "Round-corner play rug", "Toy train locomotive root"):
        assert name in objects
    train = bpy.data.collections["05 | Story props - railway modules and tracks"]
    assert "Toy train locomotive root" in train.objects
    assert len(objects["Toy train locomotive root"].children) > 8
    assert "Round-corner play rug" not in train.objects
else:
    raise ValueError(f"Unknown location: {mode}")
print(f"PASS {mode}: open standalone, staging and camera controls available")

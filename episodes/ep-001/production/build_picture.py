"""Prepare the EP-001 V3.3 production picture in Blender 4.3.2."""

import argparse
from pathlib import Path
import sys

import bpy

SOURCE_FPS = 6
OUTPUT_FPS = 24
SECONDS = 89.5
PROOF_FRAMES = {
    "entrada": 16,
    "lanterna": 40,
    "sombra_grande": 241,
    "sombra_pequena": 151,
    "refrão": 349,
    "recapitulação": 504,
}


def ref_frame(source_frame: int) -> int:
    """Convert an approved one-based frame to the production timeline."""
    return 1 + (source_frame - 1) * OUTPUT_FPS // SOURCE_FPS


def snapshot(scene: bpy.types.Scene, frame: int) -> tuple:
    """Read the keyed transforms, beam and active camera at a reference frame."""
    scene.frame_set(frame)
    objects = bpy.data.objects
    names = ("Flashlight", "Flashlight.Button", "Child · planted stance",
             "Child · arm -1", "Child · arm 1", "Puppy · travel", "Puppy · gaze")
    transforms = tuple(
        round(value, 5)
        for name in names for row in objects[name].matrix_world for value in row
    )
    return scene.camera.name, round(objects["Flashlight.Light"].data.energy, 4), transforms


def retime(scene: bpy.types.Scene) -> None:
    """Increase frame cadence while preserving approved poses and cuts in time."""
    if scene.render.fps != SOURCE_FPS or scene.frame_end != round(SECONDS * SOURCE_FPS):
        raise ValueError("Load the approved, unmodified V3.3 Blender scene first.")
    checkpoints = sorted({*PROOF_FRAMES.values(), 38, 39, 241, 316, 475, 490, 529,
                          *(marker.frame for marker in scene.timeline_markers)})
    approved = {frame: snapshot(scene, frame) for frame in checkpoints}
    ratio = OUTPUT_FPS // SOURCE_FPS
    for action in bpy.data.actions:
        for curve in action.fcurves:
            for key in curve.keyframe_points:
                coordinates = (key.co.x, key.handle_left.x, key.handle_right.x)
                key.co.x, key.handle_left.x, key.handle_right.x = (
                    1 + (position - 1) * ratio for position in coordinates
                )
            curve.update()
    for marker in scene.timeline_markers:
        marker.frame = ref_frame(marker.frame)
    scene.render.fps = OUTPUT_FPS
    scene.frame_end = round(SECONDS * OUTPUT_FPS)
    for frame, old in approved.items():
        result = snapshot(scene, ref_frame(frame))
        # Compare transforms numerically because Blender evaluates single-precision curves.
        if result[:2] != old[:2] or any(abs(a - b) > 0.0001 for a, b in zip(old[2], result[2])):
            raise RuntimeError(f"Timing regression at approved frame {frame}.")
    scene.frame_set(1)
    print(f"Verified {len(approved)} approved poses and cuts at {OUTPUT_FPS} fps.")


def apply_look(scene: bpy.types.Scene, samples: int) -> None:
    """Restore patio surface detail and balance the existing dusk character fills."""
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 100
    scene.cycles.samples = samples
    scene.cycles.use_denoising = False
    scene.cycles.sample_clamp_indirect = 2.0
    scene.view_settings.exposure = 0.28
    bpy.data.lights["Dusk character fill"].energy *= 1.25
    bpy.data.lights["Gate fill"].energy *= 1.15
    bpy.data.lights["Switch hand fill"].energy *= 1.12
    for material in bpy.data.materials:
        if not material.name.startswith("YardPatio.") or not material.use_nodes:
            continue
        nodes = material.node_tree.nodes
        shader = nodes.get("Principled BSDF")
        palette = next((node for node in nodes if node.type == "VALTORGB"), None)
        bump = next((node for node in nodes if node.type == "BUMP"), None)
        if shader and palette:
            material.node_tree.links.new(palette.outputs["Color"], shader.inputs["Base Color"])
        if shader and bump:
            bump.inputs["Strength"].default_value = 0.13
            material.node_tree.links.new(bump.outputs["Normal"], shader.inputs["Normal"])


def main() -> None:
    """Save a production scene and optionally render representative picture proofs."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--proofs", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.samples < 1:
        parser.error("--samples must be positive")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    retime(scene)
    apply_look(scene, args.samples)
    scene.render.filepath = "//frames/ep001_"
    bpy.ops.wm.save_as_mainfile(filepath=str(output / "Pipole_EP001_Production.blend"), compress=True)
    if args.proofs:
        scene.render.resolution_percentage = 50
        for label, approved_frame in PROOF_FRAMES.items():
            scene.frame_set(ref_frame(approved_frame))
            scene.render.filepath = str(output / f"{label}.png")
            bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()

"""Render an editable EP-001 scene to Full HD and mix its packed audio tracks."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def render_in_blender(args: list[str]) -> None:
    """Render missing PNGs and export a WAV from the scene's sequencer."""
    import bpy

    output = Path(args[0])
    settings = json.loads(args[1])
    scene = bpy.context.scene
    fps = scene.render.fps / scene.render.fps_base
    if fps != 24 or scene.frame_start != 1:
        raise ValueError("Expected a 24 fps production scene starting at frame 1.")
    for name in ("RIG • Pipolê", "RIG • Cachorro do Pipolê"):
        rig = scene.objects.get(name)
        if rig is None or rig.type != "ARMATURE" or rig.animation_data is None:
            raise ValueError(f"Production character rig missing: {name}")
    editor = scene.sequence_editor
    sounds = [] if editor is None else [strip for strip in editor.strips if strip.type == "SOUND"]
    if len(sounds) != 3 or any(not strip.sound or not strip.sound.packed_file for strip in sounds):
        raise ValueError("Open the audio proof .blend with its three packed sound tracks.")

    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.use_persistent_data = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.compression = 15
    scene.cycles.use_denoising = True
    scene.cycles.samples = settings["samples"]
    settings["frame_end"] = scene.frame_end
    manifest = output / "render-settings.json"
    if manifest.exists():
        if json.loads(manifest.read_text(encoding="utf-8")) != settings:
            raise ValueError("Choose a fresh output directory for different render settings.")
    else:
        if any((output / "frames").glob("frame_*.png")):
            raise ValueError("Choose a fresh output directory for unverified existing frames.")
        manifest.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")

    frames = output / "frames"
    frames.mkdir(exist_ok=True)
    temporary = frames / "render-in-progress.png"
    for frame in range(1, scene.frame_end + 1):
        final = frames / f"frame_{frame:05d}.png"
        if final.is_file() and final.stat().st_size > 0:
            continue
        scene.frame_set(frame)
        scene.render.filepath = str(temporary)
        bpy.ops.render.render(write_still=True)
        temporary.replace(final)

    bpy.ops.sound.mixdown(
        filepath=str(output / "mix.wav"), container="WAV",
        codec="PCM", format="S16", mixrate=48000, channels="STEREO",
    )


def main() -> None:
    """Run Blender and FFmpeg from Python on Windows, macOS, or Linux."""
    if "--" in sys.argv:
        blender_args = sys.argv[sys.argv.index("--") + 1:]
        if blender_args[:1] == ["--blender-stage"]:
            render_in_blender(blender_args[1:])
            return

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", type=Path, help="The .blend with updated characters and packed audio")
    parser.add_argument("--output", type=Path, default=Path("build/ep001_fhd"))
    parser.add_argument("--blender", default="blender", help="Blender executable or absolute path")
    parser.add_argument("--ffmpeg", default="ffmpeg", help="FFmpeg executable or absolute path")
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--threads", type=int, default=0, help="Blender threads; zero uses the default")
    args = parser.parse_args()
    scene_path = args.scene.resolve()
    output = args.output.resolve()
    if not scene_path.is_file():
        parser.error(f"Scene file does not exist: {scene_path}")
    if args.samples < 1 or args.threads < 0:
        parser.error("Samples must be positive and threads cannot be negative.")
    output.mkdir(parents=True, exist_ok=True)
    with scene_path.open("rb") as source:
        settings = {"source_sha256": hashlib.file_digest(source, "sha256").hexdigest(),
                    "samples": args.samples}
    blender = [args.blender, "-b", str(scene_path)]
    if args.threads:
        blender.extend(["-t", str(args.threads)])
    subprocess.run(blender + [
        "--disable-autoexec", "--python-exit-code", "1", "-P", str(Path(__file__).resolve()),
        "--", "--blender-stage", str(output), json.dumps(settings),
    ], check=True)
    manifest = json.loads((output / "render-settings.json").read_text(encoding="utf-8"))
    duration = f"{manifest['frame_end'] / 24:.9f}"
    video = output / "Pipole_EP001_FHD.mp4"
    provisional = output / "encoding-in-progress.mp4"
    subprocess.run([
        args.ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
        "-framerate", "24", "-start_number", "1", "-i", str(output / "frames" / "frame_%05d.png"),
        "-i", str(output / "mix.wav"), "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-t", duration, "-movflags", "+faststart", str(provisional),
    ], check=True)
    provisional.replace(video)
    print(video)


if __name__ == "__main__":
    main()

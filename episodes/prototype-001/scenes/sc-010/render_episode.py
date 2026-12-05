"""Render the Pipolê shadow scene with Blender, Python, and FFmpeg."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
from time import perf_counter

from timing import DURATION, FPS as EDIT_FPS, edit_time

SCENE = Path(__file__).resolve().parent
STILL_FRAMES = tuple(round(edit_time(second) * EDIT_FPS) + 1 for second in (4.79, 14.82, 18.0))


@dataclass(frozen=True)
class Preset:
    """Specify a delivery resolution, sample count, and frame step."""

    width: int
    samples: int
    step: int
    crf: int


PRESETS = {
    "preview": Preset(640, 8, 2, 20),
    "final": Preset(1920, 24, 1, 17),
    "stills": Preset(1920, 32, 1, 17),
}


def executable(name: str, override: str | None = None) -> str:
    """Resolve a tool in PATH or discover a standard Windows Blender install."""
    if override:
        path = Path(override).expanduser()
        if path.is_file():
            return str(path.resolve())
        raise SystemExit(f"{name} executable does not exist: {path}")

    found = shutil.which(name)
    if found:
        return str(Path(found).resolve())

    if name == "blender" and os.name == "nt":
        roots = {os.environ.get("ProgramW6432"), os.environ.get("ProgramFiles")}
        installs = [
            path for root in roots if root
            for path in Path(root).glob("Blender Foundation/Blender*/blender.exe")
        ]
        if installs:
            return str(max(installs, key=lambda path: tuple(
                int(part) for part in re.findall(r"\d+", path.parent.name)
            )))
        raise SystemExit("Blender was not found. Pass --blender with the full path to blender.exe.")
    raise SystemExit(f"{name} was not found on PATH.")


def run(command: list[str], cwd: Path, capture: bool = False) -> str:
    """Run a tool without a shell and propagate a failing exit status."""
    result = subprocess.run(command, cwd=cwd, check=True, text=True, capture_output=capture)
    return result.stdout if capture else ""


def prepare_frames(frames: Path, expected: range) -> None:
    """Make Blender's stepped frame names contiguous for FFmpeg image2 input."""
    actual = sorted(frames.glob("frame_*.png"))
    wanted = [frames / f"frame_{number:04}.png" for number in expected]
    if actual != wanted or any(path.stat().st_size == 0 for path in actual):
        raise RuntimeError(f"Incomplete frame sequence: expected {len(wanted)}, found {len(actual)}.")
    for index, source in enumerate(actual, start=1):
        source.rename(frames / f"sequence_{index:04}.png")


def verify_video(ffprobe: str, output: Path, fps: int, width: int, height: int) -> None:
    """Check the integrated cut's duration, frame count, and media streams."""
    payload = json.loads(run([
        ffprobe, "-v", "error", "-show_entries",
        "format=duration:stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames,sample_rate",
        "-of", "json", "animatic.mp4",
    ], output, capture=True))
    streams = {stream["codec_type"]: stream for stream in payload["streams"]}
    video = streams.get("video", {})
    audio = streams.get("audio", {})
    if (
        video.get("codec_name") != "h264"
        or (video.get("width"), video.get("height")) != (width, height)
        or Fraction(video.get("r_frame_rate", "0/1")) != fps
        or int(video.get("nb_frames", 0)) != DURATION * fps
        or audio.get("codec_name") != "aac"
        or audio.get("sample_rate") != "48000"
        or abs(float(payload["format"]["duration"]) - DURATION) > 1 / fps
    ):
        raise RuntimeError(f"Unexpected delivery streams: {payload}")
    print(f"Verified {width}x{height} H.264 at {fps} fps, AAC 48 kHz, {DURATION}s.", flush=True)


def render_stills(
    blender: str, output: Path, blend: Path, threads: int, width: int,
) -> None:
    """Render and verify three representative PNG frames."""
    stills = output / "stills"
    stills.mkdir()
    run([
        blender, "-b", str(blend), "-t", str(threads), "-o", str(stills / "still_"),
        "-f", ",".join(str(frame) for frame in STILL_FRAMES),
    ], output)
    for frame in STILL_FRAMES:
        still = stills / f"still_{frame:04}.png"
        with still.open("rb") as image:
            header = image.read(24)
        expected_size = (width, width * 9 // 16)
        if len(header) != 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
            raise RuntimeError(f"Invalid still: {still}")
        if struct.unpack(">II", header[16:24]) != expected_size:
            raise RuntimeError(f"Unexpected dimensions for still: {still}")




def verify_ffmpeg(ffmpeg: str, mixing: bool, cwd: Path) -> None:
    """Check codec and filter availability before a potentially lengthy render."""
    encoders = run([ffmpeg, "-hide_banner", "-encoders"], cwd, capture=True)
    filters = run([ffmpeg, "-hide_banner", "-filters"], cwd, capture=True)
    required_filters = ("subtitles", "amix", "alimiter") if mixing else ("subtitles",)
    for name, listing in [(name, encoders) for name in ("libx264", "aac")] + [
        (name, filters) for name in required_filters
    ]:
        if not re.search(rf"^\s+\S+\s+{name}\s", listing, re.MULTILINE):
            raise SystemExit(f"FFmpeg is missing {name}. Install a build with libass and libx264.")

def verify_stem(ffprobe: str, stem: Path, cwd: Path) -> None:
    """Require a synchronized WAV stem with one full-length audio stream."""
    if not stem.is_file():
        raise SystemExit(f"Audio stem does not exist: {stem}")
    payload = json.loads(run([
        ffprobe, "-v", "error", "-show_entries",
        "format=duration,format_name:stream=codec_type,sample_rate,channels",
        "-of", "json", str(stem),
    ], cwd, capture=True))
    media = payload.get("format", {})
    streams = payload.get("streams", [])
    if (
        media.get("format_name") != "wav"
        or abs(float(media.get("duration", 0)) - DURATION) > 0.001
        or len(streams) != 1
        or streams[0].get("codec_type") != "audio"
        or streams[0].get("sample_rate") != "48000"
        or streams[0].get("channels") not in (1, 2)
    ):
        raise SystemExit(f"Use a {DURATION}-second mono or stereo WAV at 48 kHz: {stem}")


def audio_mapping(stems: list[Path]) -> list[str]:
    """Map the scratch stem alone or mix it with synchronized optional stems."""
    if not stems:
        return ["-map", "0:v:0", "-map", "1:a:0"]

    arguments = [argument for stem in stems for argument in ("-i", str(stem))]
    indices = range(1, len(stems) + 2)
    formats = "".join(
        f"[{index}:a]aformat=sample_rates=48000:channel_layouts=stereo[a{index}];"
        for index in indices
    )
    mix = "".join(f"[a{index}]" for index in indices)
    mix += f"amix=inputs={len(stems) + 1}:duration=first:normalize=0,"
    mix += "alimiter=limit=0.95:level=false:latency=true[audio]"
    return [*arguments, "-filter_complex", formats + mix, "-map", "0:v:0", "-map", "[audio]"]

def render_movie(
    blender: str, ffmpeg: str, ffprobe: str, output: Path, blend: Path,
    frames: Path, preset: Preset, threads: int, width: int, stems: list[Path],
) -> None:
    """Render the requested frame sequence, add scratch audio and burn captions."""
    expected = range(1, DURATION * EDIT_FPS + 1, preset.step)
    run([
        blender, "-b", str(blend), "-t", str(threads), "-s", "1",
        "-e", str(expected[-1]), "-j", str(preset.step), "-a",
    ], output)
    prepare_frames(frames, expected)

    run([sys.executable, str(SCENE / "build_scratch_audio.py"), "scratch_effects.wav"], output)
    # The FFmpeg subtitles filter receives a portable, relative filename.
    shutil.copyfile(SCENE / "scratch_dialogue.srt", output / "scratch_dialogue.srt")
    fps = EDIT_FPS // preset.step
    run([
        ffmpeg, "-hide_banner", "-loglevel", "warning", "-nostdin",
        "-framerate", str(fps), "-start_number", "1", "-i", "frames/sequence_%04d.png",
        "-i", "scratch_effects.wav", *audio_mapping(stems),
        "-vf", "subtitles=scratch_dialogue.srt:force_style='FontName=Arial,FontSize=19,Outline=1.6,Shadow=0,MarginV=15'",
        "-c:v", "libx264", "-crf", str(preset.crf), "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-t", str(DURATION), "-movflags", "+faststart", "animatic.mp4",
    ], output)
    verify_video(ffprobe, output, fps, width, width * 9 // 16)


def main() -> None:
    """Run one render preset and place its outputs in a fresh directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preset", choices=PRESETS, help="Quality and output profile.")
    parser.add_argument("--output", required=True, type=Path, help="New output directory.")
    parser.add_argument("--blender", help="Path to the Blender executable.")
    parser.add_argument("--width", type=int, help="Override the preset width in pixels.")
    parser.add_argument("--samples", type=int, help="Override the Cycles samples per pixel.")
    parser.add_argument("--threads", type=int, default=min(8, os.cpu_count() or 1))
    parser.add_argument("--dialogue", type=Path, help="Optional synchronized 48 kHz WAV dialogue stem.")
    parser.add_argument("--music", type=Path, help="Optional synchronized 48 kHz WAV music stem.")
    args = parser.parse_args()

    preset = PRESETS[args.preset]
    width = preset.width if args.width is None else args.width
    samples = preset.samples if args.samples is None else args.samples
    if width < 32 or width % 32 or min(samples, args.threads) < 1:
        parser.error("Width must be a multiple of 32 (at least 32). Samples and threads must be positive.")

    blender = executable("blender", args.blender)
    movie = args.preset != "stills"
    stems = [path.expanduser().resolve() for path in (args.dialogue, args.music) if path]
    if stems and not movie:
        parser.error("The stills preset does not use audio stems.")
    ffmpeg = executable("ffmpeg") if movie else ""
    ffprobe = executable("ffprobe") if movie else ""
    output = args.output.expanduser().resolve()
    if output.exists():
        parser.error(f"Output already exists. Choose a fresh directory: {output}")
    if movie:
        verify_ffmpeg(ffmpeg, bool(stems), Path.cwd())
    for stem in stems:
        try:
            verify_stem(ffprobe, stem, Path.cwd())
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            parser.error(f"Could not inspect audio stem {stem}: {error}")
    output.mkdir(parents=True)
    frames = output / "frames"
    blend = output / "scene.blend"
    started = perf_counter()

    try:
        run([
            blender, "-b", "-t", str(args.threads), "--python-exit-code", "1",
            "-P", str(SCENE / "build_animatic.py"), "--", "--blend", str(blend),
            "--frames", str(frames), "--width", str(width), "--samples", str(samples),
        ], output)
        if movie:
            render_movie(blender, ffmpeg, ffprobe, output, blend, frames, preset, args.threads, width, stems)
        else:
            render_stills(blender, output, blend, args.threads, width)
    except (OSError, RuntimeError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        if isinstance(error, subprocess.CalledProcessError) and error.stderr:
            print(error.stderr, file=sys.stderr, end="")
        raise SystemExit(f"Render failed: {error}. Partial output is in {output}.") from error
    print(f"Completed in {perf_counter() - started:.1f}s. Output: {output}")


if __name__ == "__main__":
    main()

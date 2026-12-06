"""Validate synchronized EP-001 production stems and assemble a stereo review mix."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import shutil
import struct
import subprocess
from tempfile import TemporaryDirectory

SAMPLE_RATE = 48_000
DURATION = 89.5
SAMPLE_COUNT = round(DURATION * SAMPLE_RATE)
PAUSE_START = 79 * SAMPLE_RATE
PAUSE_END = round(81.5 * SAMPLE_RATE)
MAX_PAUSE_DBFS = -65.0
ROLES = ("dialogue", "vocals", "instrumental", "sfx")


def run(tool: str, *args: str) -> bytes:
    """Run a media tool and preserve its diagnostic on failure."""
    result = subprocess.run([tool, *args], capture_output=True, check=False)
    if result.returncode:
        diagnostic = result.stderr.decode(errors="replace").strip()
        raise ValueError(f"{tool} failed: {diagnostic or result.returncode}")
    return result.stdout


def validate_wav(ffprobe: str, path: Path, role: str, *, stereo: bool = False) -> int:
    """Require a full-length 48 kHz WAV and return its channel count."""
    if not path.is_file():
        raise ValueError(f"{role}: WAV file not found: {path}")
    properties = json.loads(run(
        ffprobe, "-v", "error", "-show_entries",
        "format=duration,format_name:stream=codec_type,sample_rate,channels",
        "-of", "json", str(path),
    ))
    info = properties.get("format", {})
    streams = properties.get("streams", [])
    stream = streams[0] if len(streams) == 1 else {}
    channels = stream.get("channels")
    supported_channels = (2,) if stereo else (1, 2)
    if (
        info.get("format_name") != "wav"
        or stream.get("codec_type") != "audio"
        or stream.get("sample_rate") != str(SAMPLE_RATE)
        or channels not in supported_channels
    ):
        layout = "stereo" if stereo else "mono or stereo"
        raise ValueError(f"{role}: use a {layout} WAV at 48 kHz: {path}")
    duration = float(info.get("duration", 0))
    if not math.isfinite(duration) or abs(duration - DURATION) > 0.001:
        raise ValueError(f"{role}: expected {DURATION:.3f}s, got {duration:.3f}s: {path}")
    return channels


def check_pause(ffmpeg: str, path: Path, role: str, channels: int) -> float:
    """Verify the approved 79–81.5 s gap using samples before any mixing."""
    audio = run(
        ffmpeg, "-v", "error", "-nostdin", "-i", str(path), "-map", "0:a:0",
        "-af", f"atrim=start_sample={PAUSE_START}:end_sample={PAUSE_END}",
        "-f", "f32le", "-c:a", "pcm_f32le", "pipe:1",
    )
    if len(audio) != (PAUSE_END - PAUSE_START) * channels * 4:
        raise ValueError(f"{role}: the full cue-050 pause could not be decoded: {path}")
    peak = 0.0
    for (sample,) in struct.iter_unpack("<f", audio):
        if not math.isfinite(sample):
            raise ValueError(f"{role}: non-finite sample in the cue-050 pause: {path}")
        peak = max(peak, abs(sample))
    peak_dbfs = 20 * math.log10(peak) if peak else -math.inf
    if peak_dbfs > MAX_PAUSE_DBFS:
        raise ValueError(
            f"{role}: cue-050 pause at 79.000–81.500s peaks at "
            f"{peak_dbfs:.1f} dBFS; expected at most {MAX_PAUSE_DBFS:.0f} dBFS: {path}"
        )
    return peak_dbfs


def mix_stems(ffmpeg: str, ffprobe: str, stems: dict[str, Path], output: Path) -> None:
    """Sum the validated stems at their supplied levels and verify the result."""
    arguments = [argument for role in ROLES for argument in ("-i", str(stems[role]))]
    tracks = "".join(
        f"[{index}:a]aformat=sample_rates={SAMPLE_RATE}:channel_layouts=stereo"
        f"[track{index}];"
        for index in range(len(ROLES))
    )
    sources = "".join(f"[track{index}]" for index in range(len(ROLES)))
    mix = (
        f"{tracks}{sources}amix=inputs={len(ROLES)}:duration=longest:normalize=0,"
        f"apad=whole_len={SAMPLE_COUNT},atrim=end_sample={SAMPLE_COUNT},"
        "alimiter=limit=0.95:level=false:latency=true[mix]"
    )

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".pipole-audio-", dir=output.parent) as directory:
        candidate = Path(directory) / "review.wav"
        run(
            ffmpeg, "-v", "error", "-nostdin", *arguments, "-filter_complex", mix,
            "-map", "[mix]", "-c:a", "pcm_s24le", str(candidate),
        )
        validate_wav(ffprobe, candidate, "review mix", stereo=True)
        # The candidate and destination share a filesystem; publishing the link cannot overwrite a mix.
        output.hardlink_to(candidate)


def main() -> None:
    """Validate the requested stem package and publish the local review WAV."""
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Place all four WAV stems at episode time zero with silence before their first events.",
    )
    for role in ROLES:
        parser.add_argument(f"--{role}", type=Path, required=True, help=f"Synchronized {role} WAV.")
    parser.add_argument("--output", type=Path, required=True, help="Path to a new review mix WAV.")
    args = parser.parse_args()

    try:
        ffmpeg, ffprobe = shutil.which("ffmpeg"), shutil.which("ffprobe")
        if not ffmpeg or not ffprobe:
            raise ValueError("Install FFmpeg and ffprobe and make both available on PATH.")
        output = args.output.expanduser().resolve()
        if output.suffix.lower() != ".wav":
            raise ValueError("The output must have a .wav extension.")
        if output.exists():
            raise ValueError(f"The output already exists: {output}")
        stems = {role: getattr(args, role).expanduser().resolve() for role in ROLES}
        for role, path in stems.items():
            channels = validate_wav(ffprobe, path, role)
            if role != "sfx":
                peak_dbfs = check_pause(ffmpeg, path, role, channels)
                print(f"{role}: cue-050 pause verified at {peak_dbfs:.1f} dBFS peak.")
        mix_stems(ffmpeg, ffprobe, stems, output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Audio delivery failed: {error}\n")
    print(f"Verified stereo review mix, 89.500 s, 48 kHz: {output}")


if __name__ == "__main__":
    main()

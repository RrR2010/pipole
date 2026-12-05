"""Render the shadow scene's scratch sound effects as a mono PCM WAV."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import math
from pathlib import Path
import random
import struct
import wave

SAMPLE_RATE = 48_000
DURATION = 20.0


@dataclass(frozen=True)
class Cue:
    """Describe the timing and timbre of one scratch effect."""

    start: float
    duration: float
    gain: float
    pitch: float
    texture: float


CUES = (
    Cue(2.50, 0.075, 0.065, 145.0, 0.52),  # sfx-010: first setup paw
    Cue(3.20, 0.070, 0.052, 155.0, 0.58),  # sfx-020: second setup paw
    Cue(8.10, 0.085, 0.082, 130.0, 0.50),  # sfx-030: side step
    Cue(15.25, 0.100, 0.096, 110.0, 0.54),  # sfx-040: hop landing
    Cue(17.50, 0.185, 0.038, 95.0, 0.93),  # sfx-050: breathy play-bow huff
)


def render_cue(samples: bytearray, cue: Cue, seed: int) -> None:
    """Write a short filtered noise pulse with a pitched body over silence."""
    noise = random.Random(seed)
    start = round(cue.start * SAMPLE_RATE)
    length = round(cue.duration * SAMPLE_RATE)
    filtered_noise = 0.0
    for index in range(length):
        position = index / (length - 1)
        attack = min(1.0, position * 15.0)
        envelope = attack * (1.0 - position) ** 3
        filtered_noise += 0.32 * (noise.uniform(-1.0, 1.0) - filtered_noise)
        phase = math.tau * cue.pitch * index / SAMPLE_RATE
        body = math.sin(phase)
        amplitude = cue.gain * envelope
        value = amplitude * (cue.texture * filtered_noise + (1.0 - cue.texture) * body)
        struct.pack_into("<h", samples, (start + index) * 2, round(value * 32_767))


def main() -> None:
    """Write a complete 20-second scratch effect stem to the requested path."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Destination WAV path.")
    args = parser.parse_args()

    samples = bytearray(round(DURATION * SAMPLE_RATE) * 2)
    for seed, cue in enumerate(CUES):
        render_cue(samples, cue, seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(args.output), "wb") as audio:
        audio.setparams((1, 2, SAMPLE_RATE, 0, "NONE", "not compressed"))
        audio.writeframes(samples)


if __name__ == "__main__":
    main()

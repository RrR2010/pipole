"""Shared duration and beat-by-beat timing for the shadow scene."""

FPS = 24
DURATION = 12

# Keep dialogue readable and compress the space between actions.
BEATS = (
    (0.0, 0.0), (3.8, 0.55), (4.46, 1.0), (4.60, 1.32),
    (4.79, 1.49), (5.26, 1.82), (5.8, 2.23), (7.5, 3.93),
    (8.08, 4.48), (11.2, 5.65), (13.0, 7.45), (14.43, 8.6),
    (15.25, 9.24), (16.95, 10.25), (20.0, DURATION),
)


def edit_time(second: float) -> float:
    """Map an original staging key to the revised cut in seconds."""
    for (start, target), (end, next_target) in zip(BEATS, BEATS[1:]):
        if start <= second <= end:
            return target + (second - start) * (next_target - target) / (end - start)
    raise ValueError(f"Staging time is outside the scene: {second}")

# EP-001 V4 · first G2 review cut

**O gigante e a bolinha** is a 68-second Blender blocking pass based on the [approved G1 screenplay](../story-g1-v4.md). It is not a finished episode or a G2 approval. The old cut is preserved; do not treat this as a technical migration.

## What to review

| Time | Picture and sound |
| --- | --- |
| 0–6 s | Ball rolls and taps the wall before the puppy enters the beam, brakes and spots the silhouette. |
| 6–15 s | Pipolê tries asking the giant and the puppy backs toward the light. |
| 15–28 s | The puppy raises one paw. Look for the matching wall movement without sound. |
| 28–47 s | A single wide shot holds the flashlight, puppy and wall during the approach, followed by the nose-nudge close-up. |
| 47–61 s | The puppy deliberately brings the big shadow back and play-bows. Pipolê initially recoils, then joins the joke. |
| 61–68 s | Ball rolls back and taps the wall again, using the ending fallback from G1. |

Reuses the V3.3 yard, lamp and simple performance proxies. New art is one matte ball. Rough contacts, simplified locomotion, 6 fps blocking, scratch text-to-speech and procedural sound effects are intentional. There is no sung refrain, lip sync, released media, paid voice or replacement character mesh. The private review delivery contains the video and editable scene.

## Rebuild

Requires Blender 5.2 (verified), Python with NumPy, and FFmpeg. For optional scratch voices, put eSpeak NG on PATH or set `PIPOLE_ESPEAK`; pass `--no-voice` for effects only.

1. Use the [historical V3.3 builder](../animatic/README.md) to produce `Pipole_EP001_Animatic_V3_3.blend`. Keep it unchanged.
2. From the repository root, in PowerShell (adapt paths for other shells):

```powershell
blender -b -Y PATH_TO_V33_BLEND -P episodes/ep-001/animatic-v4/stage.py -- build/v4
blender -b -Y build/v4/Pipole_EP001_V4_Animatic.blend -P episodes/ep-001/animatic-v4/verify.py
New-Item -ItemType Directory -Force build/v4/frames
blender -b -Y build/v4/Pipole_EP001_V4_Animatic.blend -o //frames/v4_ -a
python episodes/ep-001/animatic-v4/audio.py build/v4
ffmpeg -framerate 6 -i build/v4/frames/v4_%04d.png -i build/v4/Pipole_EP001_V4_Guia.wav -vf "fps=24,format=yuv420p" -c:v libx264 -c:a aac -movflags +faststart build/v4/Pipole_EP001_V4.mp4
```

`audio.py` writes a separate Portuguese SRT. The shared review copy burns these two captions; use the separate SRT when reviewing the shot unobstructed.

The automated stage check tests the 68-second length, fixed light, stopping before the entrance, elevated paw and its perspective projection, three objects in the same approach shot, the change in shadow scale, the rough nose contact and the returning ball. Also review normal playback on a phone: make sure the paw connection and the shrinking shadow are clear without dialogue.

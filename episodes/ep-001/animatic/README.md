# Rebuild the EP-001 V3.3 animatic

Use Blender 4.3.2 and Python. From the repository root:

```bash
python episodes/ep-001/animatic/build.py
```

This generates an editable `Pipole_EP001_Animatic_V3_3.blend` and copies the approved timing reference as `captions.srt` under `build/ep001_v33`. Specify `--blender` if Blender is not on the path or choose another folder with `--output`. The build reopens the result and checks the camera cuts, gesture contrast, fixed light, dog movement and pause. Nothing is linked to an external Blender file.

To regenerate scratch audio add `--audio` with Python NumPy and SciPy, eSpeak NG with `pt-br`, and FFmpeg with Rubber Band on the path. Set `PIPOLE_ESPEAK` to an alternate executable command if needed. Add `--render` to also produce an MP4 with FFmpeg/libass and libx264. The Blender file does not embed the audio; start the guide mix at frame 1. Scratch speech and singing are synthetic, with an original procedural instrumental. No music or voice was taken from another series.

The 537 animation frames are sampled at 6 fps and encoded as held frames at 24 fps for review. The same pinned dusk yard, camera and flashlight coordinates carry the distance comparison. Keep source edits separate from generated files; frame sequences, WAVs and the review MP4 are not tracked.

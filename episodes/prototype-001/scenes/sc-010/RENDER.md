# Render the shadow scene

Run the command for the intended output from the repository root. The runner generates an editable Blender file and creates a fresh output directory for each run. It keeps the original episode sources clean. The stock render uses Cycles on the CPU with denoising disabled.

Requirements: Python 3.10 or later and Blender 4.3.2 or a compatible build. Video presets also need FFmpeg and ffprobe on `PATH`, with libass for subtitles and libx264 for H.264. The stills preset needs Blender and Python only. Blender is resolved through `PATH`, an explicit path, or the standard Blender Foundation folder under Windows Program Files.

| Preset | Defaults | Deliverables |
| --- | --- | --- |
| `preview` | 640×360, 12 fps, 8 samples | Editable `scene.blend`, frame sequence, scratch audio, subtitle source, and `animatic.mp4` |
| `final` | 1920×1080, 24 fps, 24 samples | Same format at full resolution and cadence |
| `stills` | 1920×1080, 32 samples | Editable `scene.blend` and three PNGs at frames 117, 356, and 433, showing discovery, airborne test, and play bow |

Both video presets are 20 seconds with picture, scratch effects, and burned-in PT-BR captions. The child is represented by captions and the puppy has no spoken dialogue. Final refers to render quality for this scene.

## Downloadable review bundle

Extract the ZIP and open PowerShell in the folder containing `render_episode.py`. For a full render, run `py -3 render_episode.py final --output render-final`. The finished video is `render-final/animatic.mp4`.

## Windows PowerShell

```powershell
$scene = 'episodes/prototype-001/scenes/sc-010'
py -3 "$scene/render_episode.py" preview --output "$env:TEMP/Pipole Preview"
py -3 "$scene/render_episode.py" final --output "$env:TEMP/Pipole Full Render"
py -3 "$scene/render_episode.py" stills --output "$env:TEMP/Pipole Stills"
```

For a Blender installation outside the standard folders, pass the executable path:

```powershell
py -3 "$scene/render_episode.py" preview --output "$env:TEMP/Pipole Preview Custom" --blender 'C:\Program Files\Blender Foundation\Blender 4.3\blender.exe'
```

On Linux or macOS, replace `py -3` with `python3` and use an appropriate output path; for example:

```sh
python3 episodes/prototype-001/scenes/sc-010/render_episode.py preview --output /tmp/pipole-preview
```

For a mixed preview, supply synchronized, full-length 20-second WAV tracks at 48 kHz using `--dialogue`, `--music`, or both. Tracks can be mono or stereo and must start at the first video frame. The runner mixes them with the scratch effects and applies an output peak limiter. Supply stems at the intended mix levels. Captions stay visible with a dialogue stem.

```powershell
py -3 "$scene/render_episode.py" preview --output "$env:TEMP/Pipole Mixed Review" --dialogue 'C:\Pipole Audio\dialogue.wav' --music 'C:\Pipole Audio\music.wav'
```

Choose a new output directory on each run. Adjust the render with `--threads`, `--samples`, or `--width` (a multiple of 32). To estimate full-resolution render time on a workstation, run `stills --samples 24` on that machine first. The runner checks the frame sequence, PNG dimensions, and movie streams as appropriate and preserves partial output if a stage fails.

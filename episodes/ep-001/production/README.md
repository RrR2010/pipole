# EP-001 · Production picture and sound

The approved [V3.3 timing](../story-v3.3.md) is the baseline. The first production pass keeps its camera cuts, flashlight behavior, gestures and 89.5-second duration. It interpolates the approved animation onto a 24 fps timeline and restores the patio's procedural surface detail. The generated production base carries the accepted character motion controls. The character integration pass uses them to drive the published rigs.

## Rebuild the production picture

From the repository root, use Blender 4.3.2 and Python. On Linux:

```bash
python3 episodes/ep-001/animatic/build.py --output build/ep001_v33
blender -b build/ep001_v33/Pipole_EP001_Animatic_V3_3.blend -t 8 \
  --python-exit-code 1 -P episodes/ep-001/production/build_picture.py -- \
  build/ep001_production --proofs
```

The result is a 1920 × 1080 editable scene at 24 fps, plus six 960 × 540 review stills. The builder checks approved camera names, flashlight energy, and evaluated actor and prop transforms at cuts and selected action beats.

Render an image sequence to an existing `frames` directory next to the generated scene when producing the complete picture. Keep frames 1–2148 at their original numbering for the edit.

```bash
mkdir -p build/ep001_production/frames
blender -b build/ep001_production/Pipole_EP001_Production.blend -t 8 -a
```

## Integrate the character rigs

Use Blender 5.2 LTS for this pass. Supply the two privately delivered model files as inputs. The script imports editable armatures, character geometry and facial controls, keeps the staging controls, and packs character textures into the new scene. The boy's arm transfer includes a reach adjustment at the switch. His mouth follows the guide performance, with dialogue lip sync still pending.

```bash
blender -b build/ep001_production/Pipole_EP001_Production.blend \
  --disable-autoexec --python-exit-code 1 \
  -P episodes/ep-001/production/replace_characters.py -- \
  --boy /path/to/boy.blend --dog /path/to/dog.blend \
  --output build/ep001_production/Pipole_EP001_Personagens_Atualizados.blend \
  --proofs build/ep001_production/character-proofs

blender -b build/ep001_production/Pipole_EP001_Production.blend \
  --disable-autoexec --python-exit-code 1 \
  -P episodes/ep-001/production/verify_characters.py -- \
  --capture build/ep001_production/picture-timing.json

blender -b build/ep001_production/Pipole_EP001_Personagens_Atualizados.blend \
  --disable-autoexec --python-exit-code 1 \
  -P episodes/ep-001/production/verify_characters.py -- \
  --reference build/ep001_production/picture-timing.json
```

Use the integrated scene as the input for the production render. The accepted cut order, duration and physical flashlight setup come from the production base. The comparison can be reviewed in the paired large- and small-shadow stills from the same camera.

## Audio handoff

Record PT-BR dialogue and the original refrain from the approved cue table. Put dialogue, sung refrain, instrumental, and yard ambience with effects into separate 48 kHz WAV files on the same 89.5-second timeline. Start at frame 1. Preserve silence in the sung and instrumental tracks from 01:19 to 01:21.500, with yard ambience continuing. Match accepted spoken and sung lengths to the gesture cues before final lip sync. Validate and mix the four aligned tracks with FFmpeg and ffprobe on PATH:

```bash
python3 episodes/ep-001/production/prepare_delivery_audio.py \
  --dialogue dialogue.wav --vocals vocals.wav --instrumental instrumental.wav \
  --sfx yard-and-effects.wav --output build/ep001_production/review.wav
```

The script checks track lengths and silence in the dialogue, vocals and instrumental during the ambience hold. It writes a 48 kHz 24-bit stereo PCM review mix.

Final voice performances, complete rendered picture, and final cut remain to be delivered for Gate 3.

## Render the audio proof locally in Full HD

Use Blender 5.2 LTS, Python 3.11 or later, and FFmpeg with H.264 support. Open the separately shared `Pipole_EP001_Prova_de_Audio.blend` as the source. It includes the replacement character rigs and three packed sequencer tracks for dialogue, the complete song, and yard ambience with effects. The generated audio assets are distributed with the scene and kept out of Git.

```bash
python episodes/ep-001/production/render_with_audio.py /path/to/Pipole_EP001_Prova_de_Audio.blend --output build/ep001_fhd
```

Pass `--blender` or `--ffmpeg` with absolute executable paths if they are unavailable on PATH. The script renders the scene at 1920 × 1080 and 24 fps, mixes the packed tracks into stereo `mix.wav`, and encodes `Pipole_EP001_FHD.mp4`. Rerun the same command to resume the PNG sequence. Use a new output directory when changing the source scene or sample count.

The shared scene defaults to Cycles on the CPU. Use `--test-frame 151` to time and inspect the flashlight close-up in Full HD before committing to the full render. Try `--samples 4` for a fast denoised test and check fine shading before selecting a sample count for the episode. The tool prints the device and elapsed time. A test frame does not replace any frame in the episode sequence.

Use `--device OPTIX` for a compatible NVIDIA RTX card, `CUDA` for a compatible NVIDIA card, `HIP` for a compatible AMD card, `ONEAPI` for a compatible Intel card, or `METAL` for a compatible Mac. Blender checks the requested device before rendering. Changing samples or explicitly selecting a different device requires a fresh output folder to avoid mixing renders. Set `--test-frame` first and remove it when ready to render the entire episode.

For the faster Eevee pass, use the separately shared `Pipole_EP001_Ceu_Estrelado.blend`. It includes the packed sound tracks and a procedural night sky. Test a comparison shot and then render the episode with the same settings:

```bash
python episodes/ep-001/production/render_with_audio.py /path/to/Pipole_EP001_Ceu_Estrelado.blend --engine eevee --samples 16 --output build/ep001_eevee --test-frame 961
python episodes/ep-001/production/render_with_audio.py /path/to/Pipole_EP001_Ceu_Estrelado.blend --engine eevee --samples 16 --output build/ep001_eevee
```

Rebuild the star sky in a separate scene file if needed:

```bash
blender -b /path/to/Pipole_EP001_Prova_de_Audio.blend --disable-autoexec --python-exit-code 1 -P episodes/ep-001/production/add_star_sky.py -- /path/to/Pipole_EP001_Ceu_Estrelado.blend
```

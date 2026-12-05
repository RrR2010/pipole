# sc-010/task-060

- Owner and reviewer: business director, with separate visual and sound review.
- Inputs: [scene timing](../brief.md), [Blender executor handoff](task-040.md), and [sound executor handoff](task-050.md).
- Deliverable: A 20-second review MP4, source references, and reproduction instructions. Check picture legibility muted, subtitle timing, track duration, and visible contact synchronization. Record approximation and rights provenance in the episode manifest.
- A reproducible source and a review copy close this task. The full pilot remains a separate commission.

## Review assembly v001

The visual director checked the representative frame, source staging, and exact animation timing. The sound director accepted the deterministic effects and caption timing for this preview. The business director checked a still sequence across the side step, hop, landing and bow, confirmed the dog's actual shadow remained visible during the hop, and verified encoding and duration with ffprobe.

Rebuild in the Work environment from the repository root. The generator writes an editable Blender scene and 24 fps timing, with every other frame rendered for a 12 fps review. The scratch folder is intentionally separate from the episode sources.

```bash
pipole_scene=episodes/prototype-001/scenes/sc-010
pipole_output=$(mktemp -d)
blender -b -t 3 -P "$pipole_scene/build_animatic.py" -- \
  --blend "$pipole_output/scene.blend" --frames "$pipole_output/frames"
blender -b "$pipole_output/scene.blend" -t 8 -s 1 -e 479 -j 2 -a
python3 "$pipole_scene/build_scratch_audio.py" "$pipole_output/scratch_effects.wav"
ffmpeg -framerate 12 -pattern_type glob -i "$pipole_output/frames/frame_*.png" \
  -i "$pipole_output/scratch_effects.wav" \
  -vf "subtitles=$pipole_scene/scratch_dialogue.srt:force_style='FontName=DejaVu Sans,FontSize=19,Outline=1.6,Shadow=0,MarginV=15'" \
  -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 128k \
  -shortest -movflags +faststart "$pipole_output/animatic.mp4"
ffprobe -v error -show_entries stream=codec_name,nb_frames,sample_rate:format=duration \
  -of compact "$pipole_output/animatic.mp4"
```

Use the exact render output folder from the freshly generated scene. A different Blender or FFmpeg build may change the encoded bytes despite matching content and timing.

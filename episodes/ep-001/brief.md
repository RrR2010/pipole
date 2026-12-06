# Episode 001 · O cachorro gigante

Current gate: **G1 reopened**. The [v4 story package](story-g1-v4.md) is the review recommendation. See the [reopening decision](decisions.md#g1-reopened--editorial-revision) and [manifest](manifest.md).

## Historical planning and V2 shot notes

The V3 planning pass was the [V3 staging script](story-v3.md) and [yard design](yard-design.md). The camera cut below documents the V2 animatic.
Richard approved the flashlight story and gave the episode room to run beyond one minute. The first camera test ran 66 seconds. Richard asked for shorter holds, walking in place of jumps, purposeful interaction with the flashlight, and clearer flashlight and tail silhouettes. The second cut runs 47 seconds. The [performance script](performance-script.md) governs shot timing, dialogue, expressions, and sound cues.

| Time | Shot | What the viewer should see |
| --- | --- | --- |
| 0–5 s | Wide setup | Boy, flashlight, puppy, and wall. A brief insert shows the boy reaching for the switch. The puppy walks into the beam. |
| 5–12 s | Low three-quarter reveal | The tall silhouette fills the wall. The puppy looks up and startles. |
| 12–20 s | Side master | The puppy walks away from the light. The silhouette shrinks. |
| 20–28 s | Reverse reaction | The boy asks his question. The puppy considers the invitation. |
| 28–38 s | Return to the side master | The puppy walks closer to the light. The shadow grows in the same composition. |
| 38–47 s | Shared two-subject frame | The puppy waves a paw, with the projected gesture in the same frame. |

The wall and spotlight generate the projected silhouette in Blender. Dialogue appears as temporary captions. The 6 fps review uses proxy facial animation and temporary models.

## Rebuild

From the repository root on Linux, use Blender 4.3 and FFmpeg with libass. Choose an empty output directory. Render every fourth frame on the 24 fps timeline for the 6 fps review.

```bash
out=/tmp/pipole-ep001-camera
blender -b -P episodes/ep-001/build_camera_animatic.py -- "$out"
blender -b "$out/camera_animatic.blend" -s 1 -e 1125 -j 4 -a
ffmpeg -framerate 6 -pattern_type glob -i "$out/frame_*.png" \
  -vf "subtitles=episodes/ep-001/scratch_dialogue.srt" \
  -c:v libx264 -pix_fmt yuv420p "$out/camera_animatic.mp4"
```

# Episode 001 · O cachorro gigante

Richard approved the flashlight story and gave the episode room to run beyond one minute. The camera animatic tests a 66-second cut. Reuse the locked boy and puppy proxies from prototype 001. The boy operates the flashlight and the puppy performs through gaze, posture, and gesture. The dog goes from alarm to curiosity and finally greets its own giant shadow.

| Time | Shot | What the viewer should see |
| --- | --- | --- |
| 0–7 s | Wide setup | Boy, flashlight, puppy, and wall. Switch on the light before the puppy crosses into the beam. |
| 7–17 s | Low three-quarter reveal | Keep the puppy in the lower left and let the tall silhouette fill the opposite side. Hold through the raised ears. |
| 17–28 s | Side master | Show flashlight, puppy, and wall together as the puppy hops away from the light. The silhouette shrinks. |
| 28–40 s | Reverse reaction | Move in on the puppy. The boy gives the invitation. Allow time for the puppy to decide to try again. |
| 40–55 s | Return to the side master | Repeat the earlier composition as the puppy gets closer to the light. The shadow grows in the same view. |
| 55–66 s | Shared two-subject frame | Keep the raised paw and its projected echo in the picture for the greeting. |

Use the same side camera for the two size changes so viewers can compare positions directly. The wall and spotlight generate the projected silhouette in Blender. Dialogue appears as temporary captions. The animatic uses rough movement and a low sample count to test camera placement before final shot work.

## Rebuild

From the repository root on Linux, use Blender 4.3 and FFmpeg with libass. Choose an empty output directory. Render every fourth frame on the 24 fps timeline for the 6 fps review.

```bash
out=/tmp/pipole-ep001-camera
blender -b -P episodes/ep-001/build_camera_animatic.py -- "$out"
blender -b "$out/camera_animatic.blend" -s 1 -e 1581 -j 4 -a
ffmpeg -framerate 6 -pattern_type glob -i "$out/frame_*.png" \
  -vf "subtitles=episodes/ep-001/scratch_dialogue.srt" \
  -c:v libx264 -pix_fmt yuv420p "$out/camera_animatic.mp4"
```

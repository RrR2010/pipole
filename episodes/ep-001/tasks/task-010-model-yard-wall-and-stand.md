# EP-001 / Task 010 · Projection wall and flashlight stand

Owner: Modeling executor. Reviewers: Visual director and business director.
Baseline: `fa92070725e86c3e0423256a52056c2c9c67a13f`. The brief and handoff rules are in the current checkout. Keep separate model trials on separate branches from the same source baseline.

## Purpose and references

Build the next two reusable pieces for the dusk yard. The wall carries the learning demonstration. The stand supports the boy's switch press and keeps the flashlight fixed for the comparison.

- [Yard design](../yard-design.md) and [reproducible yard study](../build_yard_study.py)
- [Existing flashlight builder](../../../assets/props/flashlight.py) and [V3 staging script](../story-v3.md)
- [Asset contract and review handoff](../../../docs/studio/modeling-handoffs.md)

## Owned outputs

- `assets/environments/yard_projection_wall.py`, with `build_yard_projection_wall()` returning its root. Root sits at the center of the projection face at patio level. Local X spans the wall, local +Z is up, and the projection face has an outward normal along local −Y. Expose a named `ProjectionCenter` anchor with that orientation. The existing world face is at Y = 4.32 m.
- `assets/props/flashlight_stand.py`, with `build_flashlight_stand()` returning its root and a named `FlashlightMount` anchor for the flashlight root. Root sits at the center of the floor contact. Local +Z is up and local +Y follows the intended flashlight beam.
- `episodes/ep-001/tasks/task-010-model-yard-wall-and-stand.md` for delivery notes and references. Temporary integration scenes and generated previews may live in scratch or versioned review storage.

## Art and checks

- Match the current yard scale. The wall is roughly 12 m wide, 4.1 m high, and 0.44 m deep in the study. Keep the cream plaster nearly flat and matte in the central projection zone. Give the coping and outside edges softened cartoon bevels and use subtle detail along edges.
- The stand's current footprint is roughly 0.72 × 0.90 m. The stand is centered at world X = −1.0, Y = −4.15 m with its top near Z = 0.44 m. The existing flashlight root is at (−1.0, −4.15, 0.55) m, yaw −9° and pitch 10°. Use those settings as the test baseline and document any correction that retains beam aim. Use warm wood, eased corners and simple side detail. Place the mount so the flashlight rests flush and the button stays accessible to the boy's hand. Verify visually in a view that shows the button and the supporting surface.
- Show a wide yard view with both existing dog positions under the same lamp and camera. In the near position, the large silhouette fits inside the clear wall area. In the far position, the smaller silhouette reads clearly. Show the stand and flashlight from the switch view around the set-down or press. Include a runnable proof scene or script in review storage so the visual director can recreate the comparison.
- Run the builders in Blender 4.3.2 or record the compatible version used. Provide the exact render command, source commit or branch, a front and three-quarter view of the pieces, the comparison and switch views, actual model label, elapsed time, usage where available, and remaining limitations.

## Accepted delivery

GPT-6.2 Astra modeled both assets from the task brief. Blender 4.3.2 built two independent instances of each. The modeler measured lamp support contact at Z = 0.430 m and 0.472 m within 1 µm of the evaluated lamp mesh. The switch remains clear at Z = 0.671 m. Usage was unavailable. Both assets are original procedural geometry.

Visual direction approved the yard renders. The main silhouette reads at both distances with the same camera and lamp. Its lower portion continues naturally onto the patio. The close-up shows the body seated and the switch unobstructed. Finger contact in motion remains part of the V3 animation review.

Rebuild the integrated proof with the [yard study command](../yard-design.md). The three renders are `near.png`, `far.png`, and `flashlight.png`.

- `assets/environments/yard_projection_wall.py` Git blob `9570ac193f184015a3a21f0f1e701cc9871e7d2c`.

- `assets/props/flashlight_stand.py` Git blob `ebe0a1124260cc5faa95a3d9d364cd89801f9925`.

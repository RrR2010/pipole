# EP-001 · Production manifest

Current package: [G1 v4 story](story-g1-v4.md), approved by Richard after [reopening](decisions.md#g1-reopened--editorial-revision). The [V3.3 animatic](story-v3.3.md) remains the historical accepted Gate 2 baseline ([decision](decisions.md#g2--animatic-v33)). The [rebuild guide](animatic/README.md) regenerates its editable scene, guide sound, and captions. The V2 cut and V3 script remain historical staging references. The approved dusk [yard study](yard-design.md) remains the source of the physical projection setup; the separate daytime walkthrough never replaces that source.

| Asset | Episode use | Build source |
| --- | --- | --- |
| `flashlight` | Hero prop with grip and button contacts and a spotlight | [Builder](../../assets/props/flashlight.py) · Git blob `488f9cc81209b6097f86e9d6fe7a2c7946ee5784` |
| `yard_projection_wall` | Clear projection plane at world Y = 4.32 m | [Builder](../../assets/environments/yard_projection_wall.py) · Git blob `9570ac193f184015a3a21f0f1e701cc9871e7d2c` |
| `flashlight_stand` | Low wooden support with the flashlight parented to `FlashlightMount` | [Builder](../../assets/props/flashlight_stand.py) · Git blob `ebe0a1124260cc5faa95a3d9d364cd89801f9925` |
| `yard_patio` | 270 rounded terracotta tiles on the existing walking grade. | [Builder](../../assets/environments/yard_patio.py) · Git blob `bb5d1d5d29b41d69fa285aa8c59feb6e16ad50e0` |
| `yard_entry` | Teal gate and short fence. Named `GateHinge` and `PathCenter` controls. | [Builder](../../assets/environments/yard_entry.py) · Git blob `63edff790c9e55ebaf0164cea1855c0f5cb6a936` |
| `yard_planter` | Clay planter with repeatable seeded foliage. | [Builder](../../assets/props/yard_planter.py) · Git blob `77fc8b191139b282da6547ff49ff13295e765d91` |

[Task 010](tasks/task-010-model-yard-wall-and-stand.md) records the model review and exact source revisions. Recreate the current set with the [yard generator](build_yard_study.py). The boy and puppy have separate [working prototype rigs and rights notes](decisions.md#character-prototypes--visual-review-and-handoff). [Task 020](tasks/task-020-model-the-backyard.md) records the environment extension.

## Current reuse and review boundaries

| Unit | Pinned evidence | Status for G1 v4 |
| --- | --- | --- |
| V3.3 animatic, timing and dialogue | Exact cut and checksum in the [G2 record](decisions.md#g2--animatic-v33); source merge [PR #3](https://github.com/RrR2010/pipole/pull/3) | Historical; revised story introduces new beats and lines |
| Dusk set, projection surface, lamp and stand | Asset builders above | Reusable; verify fixed-light layout with ball and new paths |
| Prototype models, rig and material references | [Character handoff](decisions.md#character-prototypes--visual-review-and-handoff); draft [PR #4](https://github.com/RrR2010/pipole/pull/4), `3dec5764ceb62f515225cfc59ac706d0ba6eb263` | Layout and motion tests; replacement and rights remain separate |
| Production picture, takes, mix, refrain, captions, render packages | PR #4 and the [baseline audit](tasks/task-060-editorial-reopen.md) | Historical exact timing; paused for revised cut. Reuse suitable voices, short motifs, sound references and toolchain within existing rights and allowances |
| Blender, Eevee and Godot validation | PR #4 plus private `Pipole_EP001_Projeto_Godot_4_7_2.zip` and earlier opening/comparison tests | Technical evidence; no toolchain switch required |
| Revised screenplay and acceptance evidence | [G1 v4](story-g1-v4.md) and [task-060 review](tasks/task-060-editorial-reopen.md) | G1 accepted; [V4 animatic](animatic-v4/README.md) delivered for G2 review, not approved |


### V4 G2 review export

Private review: `Pipole_EP001_V4_O_Gigante_e_a_Bolinha.mp4`; 68.000 s, H.264 at 24 fps from 6 fps blocking, AAC scratch mix. SHA-256: `bdc539d785da54f7751d73346e8e431aeb8363818b51a66c178ab34535eba625`. Blender 5.2 smoke checks and full picture/audio decode passed. This is intentionally a proxy cut, awaiting Richard's G2 decision.

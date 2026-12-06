# EP-001 · Production manifest

The [V3.3 animatic](story-v3.3.md) is the accepted Gate 2 baseline ([decision](decisions.md#g2--animatic-v33)). The [rebuild guide](animatic/README.md) regenerates its editable scene, guide sound, and captions. The V2 cut and V3 script remain historical staging references. The approved dusk [yard study](yard-design.md) remains the source of the physical projection setup; the separate daytime walkthrough never replaces that source.

| Asset | Episode use | Build source |
| --- | --- | --- |
| `flashlight` | Hero prop with grip and button contacts and a spotlight | [Builder](../../assets/props/flashlight.py) · Git blob `488f9cc81209b6097f86e9d6fe7a2c7946ee5784` |
| `yard_projection_wall` | Clear projection plane at world Y = 4.32 m | [Builder](../../assets/environments/yard_projection_wall.py) · Git blob `9570ac193f184015a3a21f0f1e701cc9871e7d2c` |
| `flashlight_stand` | Low wooden support with the flashlight parented to `FlashlightMount` | [Builder](../../assets/props/flashlight_stand.py) · Git blob `ebe0a1124260cc5faa95a3d9d364cd89801f9925` |
| `yard_patio` | 270 rounded terracotta tiles on the existing walking grade. | [Builder](../../assets/environments/yard_patio.py) · Git blob `bb5d1d5d29b41d69fa285aa8c59feb6e16ad50e0` |
| `yard_entry` | Teal gate and short fence. Named `GateHinge` and `PathCenter` controls. | [Builder](../../assets/environments/yard_entry.py) · Git blob `63edff790c9e55ebaf0164cea1855c0f5cb6a936` |
| `yard_planter` | Clay planter with repeatable seeded foliage. | [Builder](../../assets/props/yard_planter.py) · Git blob `77fc8b191139b282da6547ff49ff13295e765d91` |

[Task 010](tasks/task-010-model-yard-wall-and-stand.md) records the model review and exact source revisions. Recreate the current set with the [yard generator](build_yard_study.py). [Task 020](tasks/task-020-model-the-backyard.md) records the environment extension.

## Gate 3 preparation

The [production picture and sound pass](production/README.md) derives the 24 fps scene and review mix from the V3.3 baseline. Film finishing and Gate 3 remain pending.

The [character integration](production/README.md#integrate-the-character-rigs) transfers the approved staging to the provisional editable boy and puppy rigs. The renderable character scene packs its textures and is reviewed separately from the procedural base.

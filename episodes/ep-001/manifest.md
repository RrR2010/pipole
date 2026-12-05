# EP-001 · Production manifest

The V2 animatic remains the timed camera reference. The [V3 staging script](story-v3.md) and [yard study](yard-design.md) govern the current environment pass. The yard study is an editable Blender proof with near, far and switch-detail frames.

| Asset | Episode use | Build source |
| --- | --- | --- |
| `flashlight` | Hero prop with grip and button contacts and a spotlight | [Builder](../../assets/props/flashlight.py) · Git blob `488f9cc81209b6097f86e9d6fe7a2c7946ee5784` |
| `yard_projection_wall` | Clear projection plane at world Y = 4.32 m | [Builder](../../assets/environments/yard_projection_wall.py) · Git blob `9570ac193f184015a3a21f0f1e701cc9871e7d2c` |
| `flashlight_stand` | Low wooden support with the flashlight parented to `FlashlightMount` | [Builder](../../assets/props/flashlight_stand.py) · Git blob `ebe0a1124260cc5faa95a3d9d364cd89801f9925` |

[Task 010](tasks/task-010-model-yard-wall-and-stand.md) records the model review and exact source revisions. Recreate the current set with the [yard generator](build_yard_study.py). The patio, plants and characters are represented by study geometry.

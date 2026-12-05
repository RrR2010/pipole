# 3D asset catalog

The catalog records the current reusable 3D sources and modeling commissions. Episodes pin the versions they consume. See the [modeling handoff](../docs/studio/modeling-handoffs.md) for file and review conventions.

| Asset ID | Category | State | Source and use |
| --- | --- | --- | --- |
| `flashlight` | Prop | Reusable in yard study | [Python builder](props/flashlight.py). Animated button and beam, grip and button contacts. Root at grip center, local +Y forward and +Z up. Tested in Blender 4.3.2. |
| `yard_projection_wall` | Environment | Proxy · modeling commissioned | [Yard study](../episodes/ep-001/build_yard_study.py) supplies current placement and dimensions. [Modeling task](../episodes/ep-001/tasks/task-010-model-yard-wall-and-stand.md). |
| `flashlight_stand` | Prop | Proxy · modeling commissioned | [Yard study](../episodes/ep-001/build_yard_study.py) supplies current flashlight contact height. [Modeling task](../episodes/ep-001/tasks/task-010-model-yard-wall-and-stand.md). |

The boy and puppy still use the episode's [prototype builders](../episodes/prototype-001/scenes/sc-010/build_animatic.py). Patio and planters are [yard-study geometry](../episodes/ep-001/build_yard_study.py). The episode can continue to stage shots with these sources.

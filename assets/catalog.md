# 3D asset catalog

The catalog records the current reusable 3D sources and modeling commissions. Episodes pin the versions they consume. See the [modeling handoff](../docs/studio/modeling-handoffs.md) for file and review conventions.

| Asset ID | Category | State | Source and use |
| --- | --- | --- | --- |
| `flashlight` | Prop | Reusable in yard study | [Python builder](props/flashlight.py). Animated button and beam, grip and button contacts. Root at grip center, local +Y forward and +Z up. Tested in Blender 4.3.2. |
| `yard_projection_wall` | Environment | Approved for EP-001 | [Python builder](environments/yard_projection_wall.py). Rounded coping and a clean matte face. Root at patio level with a `ProjectionCenter` anchor. |
| `flashlight_stand` | Prop | Approved for EP-001 | [Python builder](props/flashlight_stand.py). Two contoured seats and a `FlashlightMount` anchor for the approved prop. |
| `yard_patio` | Environment | Approved for EP-001 | [Python builder](environments/yard_patio.py). 270 rounded terracotta tiles on the existing walking grade. |
| `yard_entry` | Environment | Approved for EP-001 | [Python builder](environments/yard_entry.py). Teal gate and short fence. Named `GateHinge` and `PathCenter` controls. |
| `yard_planter` | Prop | Approved for EP-001 | [Python builder](props/yard_planter.py). Clay planter with repeatable seeded foliage. |

| `yard_day_vivid` | Recurring location | Reviewed daytime study | [Rebuild guide](environments/README.md). 360° nature set, story zones, walkthrough controls, and vivid materials. The dusk EP-001 source is unchanged. |
| `playroom` | Recurring location | Reviewed set study | [Python builder](environments/build_playroom.py). Independent interior for toys, crafts, and pretend play; modular railway and five review cameras. |

The boy and puppy still use the episode's [prototype builders](../episodes/prototype-001/scenes/sc-010/build_animatic.py). The reusable yard assets are assembled in the [yard study](../episodes/ep-001/build_yard_study.py). The episode can continue to stage shots with these sources.

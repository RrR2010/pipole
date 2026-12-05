# EP-001 / Task 020 · Model the backyard around the shadow stage

Owner: GPT-6.2 Astra modeling executor. Reviewers: visual director and business director.
Input: the accepted Task 010 wall and stand, the [yard study](../build_yard_study.py), the [V3 script](../story-v3.md), and three concept views covering the wide shot, reverse entrance, and material details.

## Delivery

Model a coherent cartoon backyard in one pass. Deliver separately reusable procedural builders in the files below, with each root at grade, Blender units in meters, local +Z up, no external dependencies, and stable IDs. The scene director will place the roots and preserve the shot blocking.

| Asset | Output | Brief |
| --- | --- | --- |
| `yard_patio` | `assets/environments/yard_patio.py` | Terracotta paving with softly eased edges, subtle baked-in tonal variations, and slim joints. Keep the walking surface at the existing patio grade and leave the main dog route smooth. |
| `yard_entry` | `assets/environments/yard_entry.py` | A low fence section with muted teal walk-through gate and simple rounded frame. Use a hinge-side origin as an independently rotatable gate control. Keep the clear opening wide enough for the boy and the puppy and mark the path center. |
| `yard_planter` | `assets/props/yard_planter.py` | Rounded clay pot, soil and stylized broad leaf clusters. Allow different deterministic arrangements for repeated use and keep foliage silhouette legible at wide-shot size. |

Use the reference views for shape, color, and density. The yard study governs dimensions, camera and the beam. Keep the existing cream projection wall, wood stand and flashlight as the shared approved assets. Place the new visual detail toward the edges. The center remains open for the near/far shadow demonstration. Show front and rear context in the assembled yard and capture a detail frame around the planters and paving. Check that each builder can be used twice and that the gate has an accessible hinge control.

## Concept reference

The visual direction board has three panels from left to right: the main view of the cream projection wall, the reverse view with teal garden gate, and a close detail of the paving, foliage and wood. Source artifact `exec-296c890d-cc33-4fdd-b445-0798905e442e.png`, SHA-256 `79a9dafd0b12002992db05af6852d675f04e1835d0faba57962b99761c8c2a80`. The modeling executor inspected the board before building the assets.

## Accepted delivery

GPT-6.2 Astra modeled the three pieces together using the concept board. Blender 4.3.2 built two independently named instances per piece. The builder check found 270 rounded pavers at the existing 0.008 m top grade. With the gate open at 90°, nine test rays passed across a 1.20 m-wide opening at three heights. The planter reproduced geometry exactly for the same seed. Model usage was unavailable.

Visual direction approved the rendered comparison, entry and switch detail. A short terracotta path connects the gate to the patio in the integrated set. Film-ready character motion, the production backdrop and shot lighting belong to the episode assembly pass. See the [yard study](../yard-design.md) to rebuild the evidence.

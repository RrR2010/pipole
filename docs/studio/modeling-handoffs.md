# 3D modeling handoffs

The business director assigns the work and maintains the episode task index. Visual direction defines the set, inventories existing assets, and states what each shot needs from a model. The executor can work in a Work subagent or in a separate Git-enabled chat. Both pick up the same task at the pinned baseline. Visual direction reviews the result in isolation and in the intended scene before the episode pins a version.

| Record | Location | What it carries |
| --- | --- | --- |
| Set design | Episode design brief | Layout, shot references, acting zones, and asset decisions |
| Modeling brief and delivery note | `episodes/<episode-id>/tasks/<task-id>.md` | Input commit, exact scope, owned paths, acceptance checks, output revision, evidence and review |
| 3D catalog | [assets/catalog.md](../../assets/catalog.md) | Stable asset ID, category, status, source path and supported use |
| Editable version | `assets/<category>/<asset_id>.py` or a versioned Blender source | Asset generator or manually modeled source, coordinate conventions, controls and dependencies |
| Episode manifest | `episodes/<episode-id>/manifest.md` | Accepted source commit, optional binary checksum, and scene dependencies |

## Visual references

Use the [series visual guide](visual-guide.md) for palette, shape, story zones, and phone-size review. Treat a reference series as a readability benchmark, not a source of production assets.

For a scene-level commission, visual direction supplies two to five consistent views of the same space. Include the main camera, a reverse or entrance view, and a material or prop detail when it affects the task. The brief identifies the review artifact and states which dimensions, axes and shot constraints are fixed. The executor checks the reference views before modeling and delivers a comparable scene render for review.

After G1, visual direction reviews the asset catalog and owns or commissions a versioned board **before detailed modeling**. Generate coherent concept images when an authorized tool would clarify the look; reuse sufficient approved references or draw the missing views when appropriate. Use a common layout and palette to reconcile apparent differences across views. A loose moodboard is not a layout.

Give the modeler the board and a practical drawing with approximate scale, paths, camera sides, contact points, and functional constraints such as a hinge swing or room for a character's hand. Name the reviewer, pinned inputs, and which assets are reuse, adjustment, or new. Record [reference provenance and review](records.md#reference-board-internal-visual-handoff). The director checks the views agree and the executor flags unresolved contradictions before investing in detail. This is an internal handoff, not an extra gate for Richard; low-cost proxies may be used to discover staging before the board is locked.

For a new location, commission the whole playable set, including the requested reverse angles and a use/detail view. Keep it editable with temporarily simple detail before refining individual objects. Judge the pass in the scene by action, readable silhouettes and continuity. Isolate a prop only if it needs its own complex interaction, dependency or hero close-up. The full scene does not wait for cosmetic per-prop sign-offs.

## Asset contract

- Use lower-case snake case for technical IDs and filenames. Examples are `flashlight`, `yard_projection_wall` and `flashlight_stand`. Keep the ID during revisions. Git tracks text revisions. A stored binary or preview can carry a suffix such as `flashlight_stand_v001.blend`.
- A procedural asset has one canonical Python generator in Git. Its public builder returns a named root or a typed set of controls. It can be instantiated twice in a fresh scene, with independent transforms. Record Blender version, units, axes, root and pivots, useful anchors, and dependencies in its catalog row or the task. Export a generated `.blend` when visual review or Blender append/link calls for it.
- A manually modeled or rigged asset can use the editable `.blend` as the canonical source. Keep a named top-level collection, document import and control conventions, and use packed resources or documented relative dependencies. Git can carry an appropriate small binary as agreed for the task. For larger binaries, use an agreed versioned location with a checksum and an exact retrieval reference. Generated caches, renders and project backups stay outside Git.
- Put the proposed change on a branch or supply the commit and the owned files from local work. Provide the exact Blender command used to recreate or open it, an isolated render for shape and material, an in-context render from the designated camera, and any checks or open issues. Keep review files in the authorized review location. The task links the outputs.
- The visual director reviews shape, scale, framing, animation controls and scene integration. The business director records the accepted revision in the catalog and pins it in the episode manifest. The same task records a specific revision request if needed.

## Switching chats or models

Start the new session with the repository, exact baseline commit, task link, and accessible visual references. Allow shell/Blender access if the task asks for render evidence. Have the executor report the actual model label, Blender version, elapsed time, usage if available, and changes it needed to reach the acceptance checks. Bring back a branch, commit, or agreed artifact reference. The task and catalog carry continuity between sessions.

For a model comparison, run the same brief and references on independent branches from the same baseline. Compare approved output and cleanup effort along with elapsed time and usage. Use repeatable build, silhouette/material quality and scene integration as the scoring criteria. Model choice is recorded per task.

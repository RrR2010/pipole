# sc-010/task-040

- Owner: Blender proxy executor. Reviewers: visual director and business director.
- Inputs: story [task-010](task-010.md), visual [task-020](task-020.md), and [scene brief](../brief.md).
- Deliverable: Original repeatable Blender source using primitive proxies, one shot, real shadow if practical, framing samples and render command. Create `../build_animatic.py` only; keep generated files in scratch.
- Accepted timing for execution: story's hop at 14.8 seconds takes priority over the visual draft's paw-only alternative. Keep the held gaze, side step, hop and bow readable.
- Budget: no external spend.

## Executor handoff · v001

Deliverable: [build_animatic.py](../build_animatic.py), an original primitive-only proxy scene generator. Run from the repository root with Blender 4.3.2:

```sh
blender -b -P episodes/prototype-001/scenes/sc-010/build_animatic.py -- \
  --blend /tmp/pipole/scene.blend --frames /tmp/pipole/frames --sample-frame 218
blender -b /tmp/pipole/scene.blend -s 1 -e 479 -j 2 -a
```

The generator saves an editable Blender scene and optionally renders a still. The shot has a 24 fps edit timeline and is sampled at 12 fps for preview. The floor shadows are cast by the scene's directional light. No imported models, textures, or third-party media are used. Timeline markers record step contact at 8.08 s, takeoff near 14.43 s, hop contact at 15.25 s, and play bow at 16.95 s.

Verified in Work: editable scene saved and representative frame 218 rendered with Cycles CPU. Rendered and visually checked frames 109, 194, 313, 356, 367, and 433. Both characters and the puppy's shadow remain in frame. The jump apex and contact poses are distinct. Two-sample renders have visible grain and the child is a coarse proxy. The integrated review still needs to verify motion and synchronization through the full shot. Review owner: visual director. Receiving owner: editing.

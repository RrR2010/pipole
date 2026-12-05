# Episode 001 · Yard design and first prop

The episode takes place in a small family yard at dusk. The boy enters from the left with his flashlight and puts it on a low support. The central terracotta patio is the dog's acting area. A cream plaster wall has a clear central surface for the shadow. Keep greenery and planters near the edges. The warm flashlight should read immediately against the cooler dusk.

Use the same wide setup for the explanatory comparison. Mark a near and a far position in the staging, with the flashlight kept fixed. The yard study physically renders both dog positions against the same wall. The shorter distance to the source makes the silhouette larger in this setup.

The first reusable hero prop is the flashlight. Its separate root, grip anchor, button anchor, and beam allow a carry, a set-down, and a visible switch press. The silhouette uses a broad bezel, a short grip, and a raised button. Test the button contact and the flashlight's orientation before animating the close shot. The [asset catalog](../../assets/catalog.md) records the reusable pieces used for the current yard study.

The yard uses a reusable plaster wall, wooden stand, terracotta patio, entrance gate and seeded planters. A reverse render checks the entry path and gate. The gate can be posed for the boy's arrival when shot animation begins.

The [recurring daytime 360° set](../../assets/environments/README.md) adds the porch, tangerine tree, garden and story props, with a vivid-color walkthrough. It is separate from this controlled dusk shadow study. Use this page for the EP-001 projection setup.

## Review sources

- [V3 performance script](story-v3.md)
- [Flashlight generator](../../assets/props/flashlight.py)
- [Yard study](build_yard_study.py)

From the repository root, build the editable scene and its four reference frames:

```bash
blender -b -t 8 --python-exit-code 1 -P episodes/ep-001/build_yard_study.py -- /tmp/pipole-yard-study
```

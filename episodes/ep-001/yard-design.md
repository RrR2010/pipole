# Episode 001 · Yard design and first prop

The episode takes place in a small family yard at dusk. The boy enters from the left with his flashlight and puts it on a low support. The central terracotta patio is the dog's acting area. A cream plaster wall has a clear central surface for the shadow. Keep greenery and planters near the edges. The warm flashlight should read immediately against the cooler dusk.

Use the same wide setup for the explanatory comparison. Mark a near and a far position in the staging, with the flashlight kept fixed. The yard study physically renders both dog positions against the same wall. The shorter distance to the source makes the silhouette larger in this setup.

The first reusable hero prop is the flashlight. Its separate root, grip anchor, button anchor, and beam allow a carry, a set-down, and a visible switch press. The silhouette uses a broad bezel, a short grip, and a raised button. Test the button contact and the flashlight's orientation before animating the close shot. The wall, patio and greenery are initial scene geometry. They establish composition and scale for individual modeling passes.

The next environment pass can start with the wall and low support. Keep the projection zone broad and plain, then add character through the coping, seams, wood edges, and planters near the outside of the frame.

## Review sources

- [V3 performance script](story-v3.md)
- [Flashlight generator](../../assets/props/flashlight.py)
- [Yard study](build_yard_study.py)

From the repository root, build the editable scene and its three reference frames:

```bash
blender -b -t 8 --python-exit-code 1 -P episodes/ep-001/build_yard_study.py -- /tmp/pipole-yard-study
```

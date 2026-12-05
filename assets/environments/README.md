# Recurring locations

These are independently editable Blender scenes with procedural Python as their canonical source. They do not require downloaded textures, stock models, or external Blender libraries. The preview boy and puppy come from the repository's existing prototype source.

Run from the repository root with Blender 4.3.2 and Python on the path:

```bash
python tools/build_recurring_locations.py
```

Use `--blender "/path/to/blender"` if Blender is not on the path. Choose `--only yard` or `--only playroom` to build a single set. Add `--render` for the review stills, or `--output <directory>` to override the default `build/locations`. On Windows use `python` or `py` with the same arguments. Generated files and frames are not committed.

| Location ID | Generated editable scene | Canonical pipeline |
| --- | --- | --- |
| `yard_day_vivid` | `yard/Pipole_Passeio_Cores_Vivas.blend` | [360° shell](../../episodes/ep-001/build_yard_360.py), [day and story zones](../../episodes/ep-001/build_yard_story_zones.py), [walkthrough](../../episodes/ep-001/build_yard_walkthrough.py), [vivid materials and dressing](../../episodes/ep-001/apply_yard_look.py) |
| `playroom` | `playroom/Pipole_Quarto_de_Brincar.blend` | [Playroom builder](build_playroom.py) |

Both sets use Blender units in meters and +Z up. In the yard, the patio and projection anchors stay in the existing EP-001 world frame; the entrance keeps its `GateHinge` control. The yard has a five-camera, 18-second blocking pass and two additional art cameras. It is a daytime visual development source, not an updated edit or mix of the episode. The [original dusk study](../../episodes/ep-001/yard-design.md) remains available separately.

In the playroom, the far wall is +Y and the window is +X. The room is a separate location, not an interior fitted inside the exterior model. The camera collection holds five framings. Hide the railway collection to clear the rug without removing the permanent room, or hide the characters to work with an empty set. The train has a named transform root. To build the room without the prototype cast, invoke the generator without the optional proxy directory: `blender -b --python-exit-code 1 -P assets/environments/build_playroom.py -- build/empty_playroom --blend-only`.

See the [visual guide](../../docs/studio/visual-guide.md) for color, light, story zones, and camera review conventions. For validation, run `tools/verify_recurring_locations.py` inside Blender with `-- yard` or `-- playroom` after opening the corresponding generated scene.

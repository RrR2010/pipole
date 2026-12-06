# EP-001 decisions

## G1 reopened · Editorial revision

- Owner: Richard. Authorized on 2026-12-06 (São Paulo) by the [story-first studio commission](../../production/decisions/004-story-first-editorial-direction.md).
- Richard approved the revised [G1 v4 screenplay](story-g1-v4.md) on 2026-12-06 (São Paulo) and commissioned the animatic. Scope is reversible blocking and scratch sound for the G2 review. The prior V3.3 G2 approval applies only to that historical revision.
- Pause V3.3-specific finishing: inherited shot timing and performance retarget, dialogue/take selection, lip sync, long refrain, production mix/captions, lighting/export queues and final cut. Draft [PR #4](https://github.com/RrR2010/pipole/pull/4) at `3dec5764ceb62f515225cfc59ac706d0ba6eb263` is a historical picture/sound and toolchain reference for this commission. The new cut requires new G2 and G3 decisions.
- Reuse accepted location/assets, prototype performance evidence and build/render tests as appropriate. The release model and rights dependency below still applies. Retain private renders, mixes and Godot exports with their original versions.
- Receiver: Richard for G1; the Business Director re-commissions only the affected units after the relevant approval.

## G2 · Animatic V3.3

Historical approval preserved for V3.3. See the reopening decision above for the active gate.

- Decision owner: Richard. Approved 2026-12-05; authorized integrating the reviewed version into the repository.
- Exact reviewed cut: `Pipole_EP001_O_Cachorro_Gigante_V3_3.mp4`, 89.5 seconds; SHA-256: 8b188bccebce4f625303e49938b8304bd7bcde78c7192cf08e8bd4ced28666be.
- Accepted: the surprise line after the recoil, grande/pequena wording and matching hand shapes, 24-second original refrain with simple choreography, and the 2.5-second ambience-only pause before the concluding explanation.
- Bound inputs: [story and timing](story-v3.3.md), [production manifest](manifest.md), and the [reproducible Blender and audio sources](animatic/README.md).
- Unblocked: refine performances, plan final voice and singing, and prepare production lighting and sound within approved allowances. Match those revisions to the accepted beat and gesture timings before lip sync. Film finishing and G3 are pending.
- Publication was not authorized. No renders, protected media references, paid voice work or release were included by this merge.

## Character prototypes · Visual review and handoff

- Richard closed the visual modeling pass on the boy and puppy on 2026-12-05 (São Paulo time). These are approved as working prototypes for local shot tests, not as release assets or a Gate 3 approval.
- The reviewed Blender files are `Pipole_Rig_Olhos_v2.blend` (boy, final eye pass) and `Cachorro_Pipole_Rig_Sorriso.blend` (puppy, quadruped rig and revised smile). Retrieve them from the private delivery. Use `build/characters/` for local copies; the repository already ignores `build/`. Do not commit the meshes, textures, prototype renders, or private artifact links to the public repository.
- Next picture check: test the boy's flashlight grip, the puppy's reaction against the practical shadow, and the duo's dance in the existing production scene. Preserve the approved animatic beats and leave lip sync out of this pass. Reopen modeling or rigging only for defects visible in those shots.
- Before final production use or release, Richard plans to replace the Tripo-derived prototype meshes with newly sourced models that have documented rights for the intended use. See the [Tripo plan comparison](https://www.tripo3d.ai/pricing) and [terms](https://www.tripo3d.ai/terms). Check retargeting, scale, prop contact and the puppy's silhouette again with the replacement assets. This record does not replace any scene assets or authorize publishing.

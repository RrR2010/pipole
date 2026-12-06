# EP-001 · task-060 · Story redevelopment under Decision 004

- Commissioner and integrator: Business director. Story Director develops; independent editorial reviewer critiques; visual/performance, sound/music, editing and production feasibility are reviewed as a combined discipline pass. Richard reviews the integrated story at G1.
- Pinned inputs: [Decision 004](../../../production/decisions/004-story-first-editorial-direction.md), [editorial guide](../../../docs/series/editorial-guide.md), [character bible](../../../docs/series/character-bible.md), historical [V3.3 Gate 2](../decisions.md#g2--animatic-v33), and draft picture/sound evidence at PR #4, commit `3dec5764ceb62f515225cfc59ac706d0ba6eb263`.
- Scope: develop and critique a replacement story and check feasibility using existing evidence. No spend, assets, production voice, new animatic, or public release.

## Evidence and alternatives

The accepted V3.3 cut is 89.5 s (SHA-256 in the G2 record). The updated-model picture proof, `Pipole_EP001_Previa_Com_Modelos_Atualizados.mp4`, has the same 89.5 s runtime and 24 fps frame count, SHA-256 `e2faeaee0dceb7c15ffd8997361072577ef5068e9b4234e628787073888ade2d`. Spot-checking at 1, 6, 10, 14, 23, 31, 39, 48, 58, 68, 78, 84 and 88 s confirmed a clear practical shadow and strong close framing. The first giant image follows the arrival and switch at about 10 s. The same comparison and hand gestures span several beats, including the 55–79 s refrain; the gaze-to-viewer explanation closes the cut before a friendly paw gesture. These are observations from frame samples and timing/caption sources; audience reaction and uninterrupted playback quality remain open checks.

| Premise | Mechanism and what it offers | Material tradeoff |
| --- | --- | --- |
| **O gigante e a bolinha** | A puppy wants his visible ball, mistakes his own shadow for a guard, then makes it part of play. Retrieval and the final reversal reward the first surprise. | Requires a controlled ball roll, a readable eyeline, and gentle suspense. The shadow must stay clear of the ball. |
| **A visita gigante** | A tail sweeps across the wall; the two investigate and later use it to surprise each other. Warm mystery and a strong returning image. | Great hook; without the ball, the puppy has less reason to persist beyond testing the shadow. |
| **Quem roubou a orelha?** | The puppy's tilt changes his outline; Pipolê hunts for the missing ear, and the puppy shows it was never lost. | Distinct visual mystery, but ear orientation may be subtle at phone size and replaces the existing near/far comparison. |
| **O cachorro de duas caudas** | Two performers overlap in the beam and try to intentionally remake a funny composite silhouette. | Strong duo farce; pose, occlusion and actor-to-shadow readability make iteration costlier. |
| **Dança do pé enorme** | The duo builds a rhythm from shadow-paw gestures; an unexpected final beat lands after a bow. | Strong musical engine; the rhythm must cause the change or it risks becoming another demonstration or appended chorus. |

## Independent critique, revision and handoff

- The independent critic originally preferred the fast visual mystery. Given the ball version, the critic favored its clearer want, asked to see the ball stop before the giant appears, and recommended one decisive mirrored gesture plus a continuous spatial comparison. The rewrite uses ball → shadow → brake, one paw test, and a single play callback without repeating the lesson.
- Feasibility review confirmed the fixed beam, wall, usable near/far layout, prototype rigs, recoil/ear/tail/paw vocabulary and working render tests. The ball is the only new prop identified in the tracked catalog. Keyed motion, a nose nudge and an obscurable contact are the lowest-cost staging. Preserve a clean wall silhouette, readable ball and warm light. Capture light/object/wall in one view during the causal move. No roar, chase or prolonged alarm. Give the soft *toc* a clean opening so it can return at the end.
- Editing and sound review focus on the object goal, the recognition hold, onset of confident steps, the returning brake/bow and final *toc*. Classic refrain timing is historical. A short motif is optional; clarity of the click/paw/ball beats wins over layering.
- Capability gaps for later assessment: consistent planted foot transitions and prop contact across retargets, facial/lip sync for new lines, and close lighting/composition fidelity between Eevee and Godot. Episode-specific fixes are the ball path, simple nudge, gaze and timing. Do not make tool migration a dependency.
- Assembled [G1 v4](../story-g1-v4.md). Internal exploration, independent criticism, revision and feasibility review were exercised on this story. They do not establish audience effectiveness, which requires the existing G2 review after Richard approves G1.

**Handoff:** Business director to Richard for G1. New downstream production is blocked on that decision; historical evidence remains pinned. No external spending, publication, or production render was initiated.

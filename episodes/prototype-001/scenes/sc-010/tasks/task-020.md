# sc-010/task-020

- Owner: Visual director
- Commissioning and reviewing role: Business director
- Inputs: [prototype brief](../../../brief.md) and [scene brief](../brief.md).
- Budget: no external spend. Design work only.
- Owned output: this file.
- Deliverable: Specify proxy staging, camera, silhouettes, shadow readability, the minimum Blender setup and acceptance checks. Describe the screen action by time and suggest an executor handoff.

## Visual handoff · v001

Use one continuous, fixed orthographic shot in 16:9 at 24 fps (frames 1–480). Angle it down roughly 35–45° so the puppy's face reads in three-quarter view and its shadow is clear on the ground. Stage the child on screen left and reserve the open right half for the puppy and its shadow. Give the dog room to travel sideways. Keep the horizon and ground free of clutter. Frame both the moving puppy and the full shadow throughout both tests.

Use warm pale matte ground, a mid-tone warm puppy, and a clearly darker shadow with recognizable ears and tail. Aim a fixed sun across the floor away from the child, with low ambient fill. Check the ground contact under the puppy's paws. If rendering the actual shadow is costly, use a simple planar proxy driven by the same stepped, lifted, and crouched poses, with aligned contact points. Label this substitution in the handoff. Keep puppy acting on separate controls for root, head, ears, tail, and one forepaw. Use original geometric primitives and reserve detailed models, facial rigs, and textures for later review.

| Time | Screen action |
| --- | --- |
| 0–5 s | Puppy trots into the clear patch and settles by the child. Establish light and dark shapes before the puppy reacts. |
| 5–11 s | Puppy looks down, then tips its head and takes one deliberate side step. The paw and shadow move together in the same frame. Hold the landing briefly so the result reads. |
| 11–16 s | Puppy stops, raises one front paw and holds, then lowers it. Let the child look between the dog and shadow during the hold. Align any spoken invitation with the pause specified by story and sound. |
| 16–20 s | Puppy makes a playful bow toward its shadow and relaxes into a wag. Let the child react without covering the dog or shadow. |

Executor handoff: create an editable Blender proxy source or repeatable generator, then deliver a low-resolution 20-second preview. Use visible timeline markers at the accepted story timings. Preserve a frame sample near 4.5, 9.0, 13.0, and 18.0 s plus the moving sequence around each test. Review at 640×360 with audio muted first. The viewer should be able to point to the puppy's focus and follow the movement and matching shadow without a cut or camera reposition. Check that the head tilt, raised paw, and bow read as distinct poses and that the ground shadow remains legible in grayscale.

Status: ready for business director review. Review evidence: this timed staging plan and the specified screening checks. Playback and contrast remain unverified until the executor delivers the preview. Source provenance: proposed original primitives. Dependencies: approved story and sound timings; render path selected by the executor.

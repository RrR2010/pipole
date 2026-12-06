# Production records and repository layout

Create paths when their first artifact exists. Keep planning, manifests, source scripts, and approved text in Git. Link sizeable or restricted media by an immutable version in the storage approved for that commission. Use repository-managed large files only after agreeing on access and size limits. Keep temporary renders, caches, secrets, and third-party material without redistribution rights outside the public repository.

```text
AGENTS.md
README.md
docs/
  master-plan.md
  studio/                        Authority, charters, workflow, record templates
  series/                        Approved editorial, visual, voice, and music guides
production/
  slate.md                       Backlog, current commission, owner, next decisions
  decisions/                     Studio, series, or cross-episode decisions
assets/
  catalog.md                     Reusable 3D assets and current source references
  characters/
  environments/
  props/
library/
  audio/<asset-id>/               Reusable audio references
episodes/
  <episode-id>/
    brief.md                     Scope, intent, budget, and delivery criteria
    tasks.md                     Live index of work, dependencies, and review status
    tasks/                       Briefs and handoffs for episode-wide tasks
    manifest.md                  Accepted revisions and package status
    decisions.md                 Gate verdicts, episode decisions and their effects
    script.md                    Beats, dialogue, and line IDs
    scenes/
      <scene-id>/
        brief.md                 Shot intent, action, and audio dependencies
        tasks/                   Briefs and handoffs by task ID
    audio/                       Cue and take sheets, stem references
    edit/                        Cut revisions, timing map, captions, review
    delivery/                    Master and preview references, release record
pipeline/                        Versioned automation, once needed
```

Use `prototype-001` or `ep-001` for production IDs. Use `sc-010`, `sh-010`, `ln-010`, and `cue-010` within their parent scope. The parent path supplies context, for example `ep-001/sc-010/sh-010`. Choose readable descriptive IDs for reusable assets. Keep identity stable across revisions, for example `ep-001_sc-010_ln-020_take-v002.wav`. Keep unpublished or restricted file links in the authorized production surface and use a safe opaque reference in a public record when needed. Record a version identifier or checksum that lets authorized agents recover the same bytes.

## Minimum records

Use the fields below as copyable Markdown structures. One record may serve several purposes on the prototype when its owner and revision are clear.

### Episode or prototype brief

- ID, responsible director, and current revision
- Audience and intended experience, logline, wants or expectations, progression and payoff; include a learning objective only when used
- Scope, intended duration, relevant series references, and dependencies
- PT-BR lines, proposed music or silence, meaningful alternatives and evidence-based criticism; feasibility, reuse, risks and review owner

### Scene brief

- Episode and scene IDs, owner, input revisions, and narrative beat
- Shot IDs and purpose, visible action, props, staging, and intended durations
- For pivotal beats: character intention or belief, emotional transition, what the audience discovers and sees first, gaze/acting emphasis, and related timing. A sentence per beat is sufficient.
- Line IDs and verbatim text, cue IDs, response pause when relevant, and dependencies between picture and audio
- Preview criteria and acceptance conditions, including dependencies that can be deferred to later passes

### Reference board (internal visual handoff)

- Board ID and revision, location and shot IDs, owner/reviewer, and the pinned script and visual references
- Two to five coherent views of the same proposal: main angle, reverse or alternate angle, and detail views where needed. Use newly generated images, sketches, or suitable approved examples; record origin and intended use.
- One practical layout with scale, character paths and camera directions. Annotate moving parts, grips, contact points, clearances, and what must stay fixed across views. Note any image-to-image inconsistencies resolved before dispatch.
- Inventory of what to reuse, what changes, what to build, and what can remain a proxy. Link the approved board and layout to the modeler's brief. Keep restricted media references in the authorized review surface.

### Gate package and decision

- Episode ID, gate ID (G1, G2, or G3), manifest/package revision, date, and exact artifact links. Include one viewing link or primary artifact and a short recommendation.
- What changed, what the gate is testing, director/quality verdicts, known exceptions or placeholders, and any scope, timing, rights or cost impact Richard must decide.
- At G1, summarize how review changed the story and why the approach is feasible. At G2, record uninterrupted viewing, scratch sound and any dialogue-muted check, with creative notes distinct from frame checks.
- Richard's verdict: approved, revise, or stop. Record it against the reviewed revision in the episode decision record; list the work unblocked or the specific paths affected by revision. Pending feedback does not authorize passing the gate.
- For G3, record the approved cut, audio and caption versions. Record release separately in the same package if Richard explicitly authorizes it, including destination. If not, mark release not authorized.

### Commission and handoff

- Task ID and commissioning director
- Assigned role, scope and owned paths, pinned inputs, dependencies, and receiver
- Deliverables and acceptance evidence, authorized tools and allowance, and due date
- Output revision and link, changes since previous pass, review evidence, cost or generation usage, and blockers. Keep live status in the [episode task index](task-management.md).
- Reviewer verdict, date, and specific changes or accepted version

### Manifest

One row per unit consumed by production or review.

| Scope and artifact ID | Owner | Input revisions | Accepted revision and location | Review result and decision link |
| --- | --- | --- | --- | --- |
| Scene, cut, asset, take, cue, or delivery | Responsible role | Exact approved sources | Commit, artifact version, or checksum | Reviewer, date, and result |

Include package ID and revision, latest integrated preview, next gate, open blockers, and cumulative hands-on time and external usage. Record the latest gate decision and its package revision; the queue tracks internal units, not Richard's approval. The manifest owner publishes a new package revision when any pinned input changes.

### Decision record

- ID, context, decision owner, date, and status
- Decision, rationale, and meaningful alternatives considered
- Affected records and revisions, approvals required again, and next owner

### Reusable asset or release record

- Asset ID or release ID, owner, accepted revision, and source references
- Relevant compatibility details such as rig, Blender version, dependencies, or audio format
- Provenance and authorized use, including origin and rights for generated assets, voices, music, and effects
- For release, exact cut, master and caption versions, quality review, Richard's decision, and published URL when available

An episode may create assets locally. Promote an asset to the shared catalog through its discipline director, after checking reuse, compatibility, and rights. Episodes pin the accepted version they used so a later catalog update leaves existing cuts reproducible.

For cross-chat Blender work, see the [modeling handoff](modeling-handoffs.md).

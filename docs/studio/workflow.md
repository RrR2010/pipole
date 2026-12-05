# Production workflow

Each stage has a versioned input, a visible exit criterion, and an accountable owner. Use the [record templates](records.md) to document them. The first run commissions one scene only.

| Stage | Work and handoff | Exit decision |
| --- | --- | --- |
| Foundation | Business director reviews vision, authority, director charters, gates, production records, folder conventions, and proposed resource limits with Richard. | Richard confirms the foundation before the business director commissions the prototype. |
| Commission | Business director pins scope, objective, time and cost limits, deliverable, review date, and participating directors. For the prototype, pick a single scene that tests the duo, one discovery, and one audiovisual timing dependency. | Business director accepts the brief and opens assigned tasks. |
| Scene design | Story director fixes the intent, actions, and line IDs. Visual proposes staging. Sound sketches performance and effects. Music proposes a cue or recommends silence. Editing combines timing. Production verifies deliverability. | Directors record a joint scene brief and settle dependencies before issuing executor tasks. |
| Animatic and timing | Executors deliver boards or simple blocking and scratch voices against the brief. Editing assembles one timed preview. Directors review together. Use representative timing for any line, cue, or action that drives animation. | Business director accepts staging and locks the baseline for production. The package includes actual timings and records any placeholders. |
| Production | Model, rig, animate, light, render, record dialogue, and produce audio as the commission requires. Directors review passes and publish accepted revisions. Lock final performance and cut timing before affected lip sync and final renders. | Discipline owners accept their outputs. Editor integrates only the revisions pinned in the manifest. |
| Review and delivery | Editing and quality review the integrated scene or episode. Production records time, cost, blockers, and reuse. Business director delivers one review package to Richard. | Richard decides whether to proceed from prototype to full pilot, or whether to publish an episode. Record the decision against the reviewed revision. |

## Handoffs and changes

1. The business director gives each commissioned director a task with pinned references, expected evidence, an owner, and a receiving role. Directors use the same format to prepare executor tasks. In Work, the business director launches or resumes those tasks and routes the delivery back to the named director for review.
2. The business director or assigned producer updates task status in the [episode queue](task-management.md) and pins accepted outputs in the manifest when the package changes. Use `planned`, `in-progress`, `in-review`, `changes-requested`, `accepted`, or `blocked`. The recipient records acceptance or a change request against a specific revision. Record the blocker and responsible owner when work cannot proceed.
3. On a downstream-affecting change, the originator records what changed, which shots, lines, or cues are affected, and the expected time or cost impact. The owner of the locked baseline chooses whether to reopen it. The producer marks affected approvals for renewed review and can leave unaffected work moving on the previous revision.
4. Hand back exact versions and review links. Use a branch or pull request for repository changes and a versioned artifact reference for large media. The receiver checks the preview and acceptance criteria, then links the accepted revision in the manifest or returns actionable notes.
5. Before rerunning a task, check whether a matching accepted output already exists. If a generation or upload times out, check the provider or artifact store before spending credits again. Keep attempts traceable and preserve accepted outputs while replacements are under review.

For example, a revised spoken line keeps its line ID and receives a new text and take revision. Sound publishes the measured duration. Editing checks the cut and pause. Visual reopens only affected shots. Music rechecks cues whose start or accent depends on the changed timing.

## Spoken dialogue with ElevenLabs

The dialogue director owns the voice guide and approves a test take for each speaking character. An executor uses the available ElevenLabs integration for scoped generation from approved line text. For the first scene, confirm tool output, playback, retrieval, and the right to use the chosen voice before relying on it for final delivery. Music and sound effects have independent briefs and can use separately approved sources.

For each accepted take, record character and line IDs, script revision, exact spoken text, voice reference, model and settings where available, date, usage or cost if available, source and rights, duration, and artifact revision. Keep credentials and restricted voice material out of the repository. Use a scratch take for staging where appropriate and flag it as temporary. When timing matters, pass the actual accepted audio and measured start, end, and pauses to editing and animation. Review pronunciation, emotion, and timing before the lip-sync and final-render handoff.

## Prototype review package

Send Richard the playable scene, a brief statement of what it tested, director sign-offs or outstanding defects, human time and external usage, and a recommendation to continue, revise, or stop. Include the manifest revision and links to the editable source and approved artifacts. Use the outcome to decide the next commission. Capture reusable findings with their evidence and follow the [learning and maintenance process](operating-model.md#learning-and-maintenance) to adopt changes in studio references.

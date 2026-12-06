# Production workflow

Richard proposes or brainstorms ideas and approves three integrated episode gates. The business director is the episode orchestrator and single point of contact. Directors and executors handle everything between those gates within the approved brief. A small commission may combine roles, not skip the decision or evidence. Use the scope of the current commission; the one-scene prototype was a bounded trial.

## The three gates

| Gate | Richard reviews | What passes and what may start |
| --- | --- | --- |
| G1 · Story | One recommendation with PT-BR screenplay and beats, character intention and change, audience experience, resolution, approximate duration, optional learning or music, feasible scope and material decisions. | Apply the [editorial rubric](../series/editorial-guide.md#internal-editorial-review): engaging premise, recognizable character choices, meaningful progression, readable action, rewarding payoff and preschool fit. When learning is present, check that it serves the story and is accurate. Pin the story revision and line IDs. Approval allows reference, scratch and animatic work. |
| G2 · Animatic | A playable low-cost whole cut with proxy performance, camera, representative scratch dialogue and intended sound, music or silence. Link sources and disclose placeholders. | Watch at normal speed: review the uninterrupted experience with intended scratch sound and, when useful, mute dialogue to check visual comprehension. Assess hook, intention, expressive acting, timing and holds, focal point, sound, redundancy and payoff. Perform technical checks separately; record evidence and actionable revisions. Pin timing, lines and cues before production; lock measured delivery before affected lip sync and expensive renders. |
| G3 · Final cut | One exact version of the edited video with final picture, mix and captions as applicable; include the quality and rights review, remaining exceptions and recommendation. | Creative and technical checks pass, or Richard explicitly accepts named exceptions. Record the accepted cut, audio and caption revisions. Record public release as a separate explicit decision in the same package; approval of a cut alone does not authorize publication or new spending. Unresolved rights or required technical delivery checks still block release. |

Use the [gate record](records.md#gate-package-and-decision) for each gate. A director's acceptance, a completed task or a silent reviewer never substitutes for Richard's approval. If a gate needs revision, change only the affected package and dependencies, then present that gate again. Unaffected work may continue. Escalate outside a gate only for a required authorization, a material change to the agreed outcome or budget, or a blocker the team cannot resolve.

## Internal creative development before G1

| Pass | Owner and output |
| --- | --- |
| A · Explore | Story explores the object, desire or situation. For an ordinary narrative, try three to five genuinely distinct mechanisms when useful. Let creative ideas develop before checking implementation cost. |
| B · Critique | An independent reviewer when available and useful cites a concrete beat, its audience effect and an actionable change. Story may defend the choice; the business director resolves material disagreement. |
| C · Develop | Story selects a premise and prepares logline, intentions, emotional progression, PT-BR screenplay, beats and payoff. Flag optional learning, music or participation and a duration range. |
| D · Revise | Challenge the opening, causality, identity, clarity with less dialogue, rhythm and payoff. Collapse redundant beats before doing another full pass. |
| E · Check feasibility | Visual, dialogue/sound, music, editing and production check required performance, reusable assets and cost or effort. For a hard beat, try alternative acting, camera, editing or proxies first. Record capability gaps separately from shot fixes. |
| F · Recommend | The business director submits one coherent G1 package, meaningful choices only, with feasibility risks and decisions requiring Richard. |

Scale the passes to the story. These are internal work steps at the existing approval boundary.

## Run the episode in integrated units

| Phase | Orchestrator's unit | Directors and executors do inside the unit |
| --- | --- | --- |
| Idea → G1 | An episode premise and short script | Use the internal creative passes above. The orchestrator submits the developed story and tradeoffs. |
| G1 → G2 | A complete location for the needed shots and an integrated animatic | Visual inventories reusable assets, then approves a board of two to five coherent images and a practical layout before detailed modeling of new sets or props. Use inexpensive proxies to test the full location first. At the same time, sound can time a scratch read and music can sketch a motif or recommend silence. Editing assembles a single cut; directors inspect actions, pacing and continuity together. |
| G2 → G3 | Production-ready picture and sound feeding one final cut | Visual leads the coordinated model, rig, animation and lighting passes. Dialogue and music can progress concurrently where timing allows. Edit integrates pinned deliverables, completes mix, compositing and captions, and runs a full viewing and technical check. The orchestrator resolves handoffs and reports only material tradeoffs. |

Default commission size is a location, a sequence, an animatic, a coherent sound package, or an integrated cut. Break a unit out only for an independent owner or dependency, a genuinely hard hero asset, or an independently reviewable risk. A prop, render, or small fix is normally a checkpoint inside the director's unit, not another assignment for the orchestrator. Require an editable version and evidence in context. When resources are tight, return a simpler but complete unit before spending on one polished corner. See the [layout and board handoff](modeling-handoffs.md#visual-references) and [dispatch rules](task-management.md#dispatch-and-review).

## Handoffs and changes

1. The business director gives each commissioned director a task with pinned references, expected evidence, an owner, and a receiving role. Directors use the same format to prepare executor tasks. In Work, the business director launches or resumes those tasks and routes the delivery back to the named director for review.
2. The business director or assigned producer updates task status in the [episode queue](task-management.md) and pins accepted outputs in the manifest when the package changes. Use `planned`, `in-progress`, `in-review`, `changes-requested`, `accepted`, or `blocked`. The recipient records acceptance or a change request against a specific revision. Record the blocker and responsible owner when work cannot proceed.
3. On a downstream-affecting change, the originator records what changed, which shots, lines, or cues are affected, and the expected time or cost impact. The owner of the locked baseline chooses whether to reopen it. The producer marks affected approvals for renewed review and can leave unaffected work moving on the previous revision.
4. Hand back exact versions and review links. Use a branch or pull request for repository changes and a versioned artifact reference for large media. The receiver checks the preview and acceptance criteria, then links the accepted revision in the manifest or returns actionable notes.
5. Before rerunning a task, check whether a matching accepted output already exists. If a generation or upload times out, check the provider or artifact store before spending credits again. Keep attempts traceable and preserve accepted outputs while replacements are under review.

For example, a revised spoken line keeps its line ID and receives a new text and take revision. Sound publishes the measured duration. Editing checks the cut and pause. Visual reopens only affected shots. Music rechecks cues whose start or accent depends on the changed timing.

## Spoken dialogue with ElevenLabs

The dialogue director owns the voice guide and approves a test take for each speaking character. An executor uses the available ElevenLabs integration for scoped generation from approved line text. For the first scene, confirm tool output, playback, retrieval, and voice usage rights before relying on it for final delivery. Before G2, use scratch reads or an authorized, bounded tool test; commit production takes only after G2 and within allowance. Music and sound effects have independent briefs and can use separately approved sources.

For each accepted take, record character and line IDs, script revision, exact spoken text, voice reference, model and settings where available, date, usage or cost if available, source and rights, duration, and artifact revision. Keep credentials and restricted voice material out of the repository. Use a scratch take for staging where appropriate and flag it as temporary. When timing matters, pass the actual accepted audio and measured start, end, and pauses to editing and animation. Review pronunciation, emotion, and timing before the lip-sync and final-render handoff.

## Bounded workflow trials

When evaluating a new production method, use a bounded scene before adopting it. A candidate when the playroom is available is the toy-train bridge: reuse the room, train and blocks where possible, and show why one bridge design works better in the story. It is an example, not a commissioned episode, and does not reopen EP-001.

Record elapsed time, Richard's time and interruptions, model or external usage where available, repeated work, and whether each gate package arrived usable on the first pass. Track where a unit stopped being complete rather than treating the number of subtasks as progress. After G3, capture reusable findings through the [learning and maintenance process](operating-model.md#learning-and-maintenance).

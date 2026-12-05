# Episode task management

Start with Markdown in Git. The business director owns orchestration from planning through the integrated review. Production coordination can prepare updates when assigned, but the business director owns the priority, dispatch, task index, and handoff of each episode. Richard receives a consolidated package at the [three production gates](workflow.md#the-three-gates). Routine task progress and fixes stay in the queue; only material blockers or decisions that require Richard interrupt a gate cycle.

| Record | Scope and contents | Writer |
| --- | --- | --- |
| `production/slate.md` | One row per prototype or episode, with its phase, next milestone, and link to its task index once commissioned | Business director |
| `episodes/<episode-id>/tasks.md` | Episode queue. One row per assigned task with status, owner, reviewer, dependencies, and link to its brief or result | Business director or assigned producer as the episode's single coordinator |
| `episodes/<episode-id>/tasks/<task-id>.md` | Brief and handoff for episode-wide work | Director prepares the brief, executor supplies delivery evidence, reviewer records the verdict |
| `episodes/<episode-id>/scenes/<scene-id>/tasks/<task-id>.md` | Same record for a task whose work belongs to one scene | Same workflow as episode-wide tasks |
| `episodes/<episode-id>/manifest.md` | Source of truth for versions accepted into the episode package | Assigned producer or business director |

Use the task index as the single source of task status. A task brief retains the output, evidence, and review decision. The manifest records what the cut actually consumes. A preview sent for review can therefore be visible in the queue before it is eligible to enter the cut.

## Dispatch and review

1. The business director opens the episode queue from its commission. Directors propose scoped work and dependencies. Make the default row an integrated location, sequence, animatic, sound package, or cut. Split out a genuinely independent dependency, owner, or reviewable risk. Keep prop inventories, render checks, and routine fixes inside the director's brief unless one of them blocks the unit or is a hero asset.
2. The coordinator dispatches tasks whose inputs are available at the required revision, usually accepted. Claim the task before starting and record who has the edit claim. Assign one writer for each mutable source, such as a Blender shot or editing timeline. Parallel work uses separate output paths, branches or worktrees when useful.
3. The executor returns the exact output revision, preview, sources, checks, and known gaps. The coordinator marks the task `in-review`. The named director accepts it or requests changes. The coordinator records the result and updates the manifest if an accepted version enters the production package.
4. Reconcile the queue at the start of a Work session, on handoff or blockage, and before closing a review cycle. For a blocked task, record the missing input or decision, who can resolve it, and what can continue meanwhile. When work resumes, reuse the same task ID and link the new revision. If another session already produced a valid result, recover that result before dispatching again.
5. Update the slate at an episode milestone. Present the latest reviewable integrated work when a gate is due, with what changed, the decision, and any impact on time or cost. Do not ask Richard to accept routine tasks. Keep detailed task updates in the episode queue.

Follow the existing states `planned`, `in-progress`, `in-review`, `changes-requested`, `accepted`, and `blocked`. Readiness is visible from the dependency column. The queue distinguishes work an executor submitted from work a director accepted.

## Isolation between episodes

Use the episode and optional scene path with the task ID in assignments and handoffs, for example `ep-001/sc-010/task-020`. Pin the series reference and asset revisions along with the episode-specific inputs. Instruct the executor which paths they may change and what to return. Tasks that modify shared series guides or assets go through a separate studio-level change. Episode work can request reuse or promotion through the owning director. Prior approved cuts keep their original references.

Example queue layout for a future commission:

| Task | Scope | Owner | Reviewer | Depends on | Status | Brief or evidence |
| --- | --- | --- | --- | --- | --- | --- |
| task-010 | Full staging of the toy-train scene: reuse audit, reference board, blocked room, all necessary props | Visual director | Business director | G1 script revision | in-progress | Integrated scene and views due |
| task-020 | Scratch dialogue and cue timing for the same scene | Sound director | Editing director | G1 line IDs and beat timing | planned | Scratch take and cue map |
| task-030 | Playable animatic for G2 | Editing director | Business director | task-010 and task-020 | planned | Cut, timings, and known placeholders |

## When a board adds value

Use GitHub Issues and Projects if multiple concurrent episodes or contributors make cross-episode filters, assignees, and a board worth maintaining. On that migration, move live task status to the issue and let the episode index link to it. Keep briefs, decisions, and artifact manifests in the repository. A separate Notion workspace would introduce a second place to reconcile during the current one-episode workflow.

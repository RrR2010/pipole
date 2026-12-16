# ChatGPT Work and the production toolchain

## Delegation in Work

Use ChatGPT Work as the production desk. Richard provides direction in the primary conversation, and the business director runs the current commission and integrates the results. Use Git for durable briefs, decisions, approved revisions, and handoffs. Each new assignment should be resumable with the information in the repository and the authorized media references.

The initial Pipolê exploration found first-level subagent tools in Work. It did not establish that a director subagent can spawn an executor. Remote delegation to Codex Cloud was also inconclusive after an authentication failure. The [ChatGPT Work help page](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) describes Work and Codex as distinct surfaces and does not specify a nested delegation limit for Work. The [Responses API](https://developers.openai.com/api/docs/guides/responses-multi-agent) documents deeper agent trees for its own API mode. That capability has to be tested separately in the Work environment.

Use one verified layer of launch authority as the operating baseline. A discipline director prepares the executor commission and later reviews the output. The business director launches or resumes the executor task and gives the executor the director's pinned brief and reviewer. The executor returns a versioned artifact and evidence. If a director session has ended, resume that role under a fresh task with the original brief and the executor handoff. Directors and executors may be siblings in the runtime while retaining their production reporting relationship. The launch tool is an operational detail: do not turn it into permission or review from Richard. The orchestrator launches integrated units and may batch a director's related modeling requirements in one assignment. Reserve high-cost models or separate specialist sessions for a documented bottleneck. Set the allowance and fallback before launching: reuse accepted assets, simplify detail, and return an editable coherent result rather than exhausting the budget on one piece. Check for already accepted artifacts before restarting. Never silently buy or expand a generation allowance.

Before depending on nested delegation, verify with a bounded, no-spend assignment. Have a director request a real executor subagent, record whether it was launched by the director, receive a small artifact and review it. The business director verifies parentage, access to the same inputs, an explicit handoff, and the final review. Record the environment, result and observed depth. A two-level pass establishes that tested path, not a universal maximum. If the result is blocked or inconclusive, retain the baseline launch pattern. Check available tools per assignment and use isolated paths for parallel work on shared files.

## Tool responsibilities

| Purpose | First production choice | Output or remaining check |
| --- | --- | --- |
| Production coordination, scripts, cue sheets and captions | ChatGPT Work, Markdown, Git, and small Python helpers where useful | Briefs, approved text, line and cue IDs, versioned manifests, and SRT captions checked against the final cut. |
| Concept and storyboard | Sketches, Inkscape and approved image generation for a coherent pre-modeling board | Visual direction pins two to five views and a practical layout before detailed modeling. Verify each view describes the same scale, materials and acting anchors; keep only approved reusable references in the series guide. |
| Modeling, rigs, animation, lip sync, compositing and render | Blender with Python for repeatable tasks; desktop UI for hands-on art review; headless mode for reproducible jobs | Editable Blender sources and per-shot frame sequences. Use the approved audio and a short phoneme-to-mouth-pose test before adding dedicated lip-sync tooling. |
| Dialogue | ElevenLabs for synthetic takes, with a scratch read as a fallback for timing | Approved PT-BR take, WAV at 48 kHz for editing, measured timings, rights and provenance. Confirm actual generation, retrieval of the source audio, and playback/import before locking a take. |
| Music, effects and mix | Use [procedural music cues](music-production.md) for short original motifs, with licensed effects or original recordings. Consider a desktop editor or a music generation service when the brief warrants it. | Dialogue, music and effects stems, cue provenance, and the stereo mix. The initial Work setup verified voice lookup only; the later audio-first pilot exercised actual generation in its own environment. Check access and allowance in each execution environment. |
| Animatic and edit | Blender Video Sequencer for the initial editable timeline. Reevaluate a dedicated editor if revision or mixing overhead warrants it. | Editable cut, timing reference, captions, and review video. |
| Encoding and technical quality | FFmpeg and ffprobe | Review MP4, delivery encode, and checks for frame rate, dimensions, duration, tracks and sync. Audio intelligibility and pacing still depend on a human or director review. |
| Media storage and review | GitHub for repository records, plus a versioned space for large or restricted media | Select the media location for the commission. Verify another authorized participant can retrieve the exact source. Keep generated frames and caches outside the Git history. Git LFS is available in the current environment; remote capacity and access are a separate check. |

The commission specifies the agreed frame rate, resolution, and audio format. Start by checking a short representative render and measuring time per frame. Prefer image sequences when rendering production shots so a partial render can resume. For heavy renders, use a machine with a measured configuration suitable for the job. The [Work documentation](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) explains desktop access to local files; web Work does not directly use a local workstation's tools. Transfer the job through the manifest and versioned media when execution happens on another machine.

## Verified in this environment

- Blender 4.3.2 rendered one 128×72 frame in background with Cycles on the CPU. The installed build reported missing OpenImageDenoise support with denoising enabled. Disabling denoising allowed the test to pass. GPU availability, production speed, and render quality remain unverified.
- FFmpeg 7.1.5 assembled the test frame with silent audio. ffprobe verified a one-second H.264 MP4 at 24 fps with AAC audio at 48 kHz.
- Python 3.12.16, Inkscape 1.4, and Git LFS 3.6.1 were available. ElevenLabs returned Brazilian Portuguese animation voices without generating audio or spending credits.
- The first representative scene should exercise an actual dialogue take, editorial timing, Blender and FFmpeg delivery, and recovery of the exact source and review versions from another session. Record elapsed and hands-on time separately.

Tool references: [Blender background rendering](https://docs.blender.org/manual/pt/4.5/advanced/command_line/render.html), [Blender Video Sequencer](https://docs.blender.org/manual/en/latest/video_editing/), [ffprobe](https://ffmpeg.org/ffprobe.html), and [Eleven Music](https://elevenlabs.io/docs/overview/capabilities/music).

## Picture review and local finishing

Use one editable scene and shared shot timings for the Work preview, reference stills, and local master. Review the movement at playback speed and inspect a few representative poses at full resolution. Check planted paws against a fixed ground feature, pause on the first reaction, and watch whether the puppy's gaze and posture identify what surprised it. A high-resolution still can reveal lighting or model issues while the preview reveals sliding and timing.

The episode's [render instructions](../../episodes/prototype-001/scenes/sc-010/RENDER.md) specify how to rebuild the scene, render, create the scratch sound bed, and assemble the review cut or master on a local machine. Record actual dimensions, frame rate, elapsed time and file sizes with the revision. Use measured output to choose the next production profile.

## Pacing a one-minute story

Use the [audio-first standard](audio-first-production.md#timing-staging-and-sound) for narrated timing and short-form experiments. The one-minute proportions below are a separate starting point, not a rule for shorts or musical sequences.

Use about 5–8 seconds to establish the situation, 35–42 seconds for attempts and discovery, and 8–12 seconds for the payoff. These ranges are starting points. Use the sixty-second cut as the budget and move time toward the beat that deserves it.

- Give each action a readable cause, then a reaction. Let the gaze land and hold for roughly a quarter second before the recoil. Give the biggest pose a short hold so the audience can read it.
- Use 3–6 seconds as a first pass for a shot with one beat. Keep the angle across several beats when viewers need to compare positions or see the full cause and effect. Cut when a new angle can reveal information or redirect attention.
- Keep ordinary glances and weight shifts small. Use sharper timing and a larger silhouette change for a surprise, a jump, or the payoff. Give each action a short preparation and a clear landing or settle.
- Spend pauses on reading, anticipation, or a chance to answer. Review at playback speed once without sound and once with sound. Check whether the intended action leads the eye before changing the camera.

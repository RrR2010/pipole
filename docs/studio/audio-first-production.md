# Audio-first production

For new Pipolê episodes, start with [musical stories](music-production.md#musical-stories): the song tells the story and supplies the timing. This guide retains the narrated experiment as reference for audio-led editing, including its reusable timing and sound checks. Fast spoken hooks, constant narration, the pilot voice, and adult explainer pacing are deliberately parked for a possible separate project. Do not bring them into the Pipolê commissioning defaults. Neither guide reopens an accepted animatic or commissions a new episode.

## What the pilot established

The private “O Monstro que Copiava Tudo” pilot put the performed narration on the timeline before staging nine shots in a 23.5-second cut. The same voice, quick phrasing and clearly placed effects worked well enough for Richard to request a picture-only revision. The refined cut changed staging, character detail, yard lighting and poses while preserving the narration, mix, captions and shot timing. This demonstrates an independently replaceable picture pass. It does not establish audience retention, an episode-wide speed target, or rights to use the test voice or meshes in a public release.

## Handoff from story to sound to picture

| Owner | Delivers | Receiver uses it to |
| --- | --- | --- |
| Story and educational direction | PT-BR beat sheet with stable line IDs, one discovery, and notes on the words that should land | Sound performs it aloud; editing can see where the meaning changes. |
| Dialogue and sound direction | Representative timed read, voice reference and delivery notes, proposed sound cues | Editing measures the actual take; visual can scout reusable assets while sound is still being prepared. |
| Editing and quality direction | Versioned beat map tied to the timed read, with caption and shot IDs | Visual blocks the sequence against audio. Sound places effects and music accents against the same clock. |
| Visual direction | Playable shot or sequence pass against the pinned timing, plus owned source files | Editing replaces picture by shot without rebuilding an accepted mix. Sound checks any effects that depend on visible contact. |
| Business director | Integrated package, evidence, dependencies and budget verdict | Richard sees one review package at the applicable existing gate. |

G1 pins the story and line IDs. Before G2, get a representative scratch read or a bounded authorized sample before locking framing or motion that depends on timing. An actual read is the clock, even when the voice is provisional. Reuse the scratch during blocking. After G2, lock the production take within the authorized allowance, reconcile any differences against the beat map, and pin timing before final animation, lip sync if needed, or costly rendering. Pin the approved mix before a picture-only revision; effects may move only if scope permits and the integrated mix can be reviewed again.

Keep narration, music/ambience and effects separately editable through the mix. Store audio, previews and editable scene files in authorized storage; Git carries the brief, cue map, checksums or version IDs, and safe references. Keep one writer for each timing map or edit timeline. A changed take opens only its affected cues and shots unless the new timing changes the structure of the cut.

## Words and voice

- Write for listening in Brazilian Portuguese. Prefer short, concrete sentences, active verbs and words a preschooler can repeat: “Olha! A sombra ficou grande.” Give each one or two short phrases one new thing to see. Start with the event or the question, not an explanation of what the episode will be about.
- Give a mini-story a visible chain: surprise, attempt, unexpected result, discovery, payoff. Let the picture prove the idea. Use playful exaggeration on a key word (“MONSTRO!”), then contrast it with a softer or more curious line. Deliver in clear, lightly musical bursts without rushing syllables or repeating the same rise and fall on every line.
- Keep the narrator consistent within a cut. The short tested the catalog voice “Lucas – Deep & Profound Narrator” with ElevenLabs; keep the accepted take and its actual settings as the performance reference, not a universal casting decision or an imitation of a specific channel. Log voice ID, model/version, settings if available, script, take ID, cost and authorized usage in the production record. Before casting anew or publishing, check availability, suitability and rights.
- Scratch first. Reuse the accepted take when the picture changes; keep one approved batch or a short test inside the given allowance instead of generating voice for every edit. Check existing takes before spending again. If the allowance runs out, continue with scratch for internal timing and flag the final-audio dependency. Do not upgrade plans or renew credits automatically.

## Timing, staging and sound

| Choice | Use it when |
| --- | --- |
| Cut, zoom or reveal | Change the view when the line reveals something, redirects attention, or changes the problem. Stay in the same frame if comparing two states (e.g. the same shadow with the flashlight near and far). An insert, reframing or quick transformation can replace a cut if it makes the change clearer. |
| Quick, legible motion | Give reactions a small preparation, a fast main action and a readable landing or hold. Make gaze precede reaction. Pick exaggeration that fits the character: for one raised paw, keep the other three planted; for a jump, make the launch and landing visible. Walk cycles need foot contact at playback speed. |
| Pause with a job | Cut accidental gaps between lines. Keep a breath that builds suspense, a hold that lets the child read the result, or a real response window after a question. Do not import the short's pace wholesale into slower audience participation or a full song. |
| Sound tied to action | Spot effects on meaningful moments: a click on switch contact, a thump on landing, or a brief rise into a reveal. Prefer a few distinct sounds to constant punctuation. Make ambience continuous where it helps place the scene. Keep music and effects out of the way of the spoken words. |

The short's average was about 2.6 seconds per shot; that is evidence from one cut, not a target. Start a brisk short with roughly 2–4 seconds where a shot carries one simple event, and let story comprehension decide when to stay longer. Check the cut without sound for visible cause and effect, then at normal speed with sound on a phone for clear words, intentional pauses, synchronized cues, captions, and effects that do not mask the voice. Faster editing cannot fix a slow or unclear action.

## Minimal beat-map contract

Use the existing episode audio/edit records. No new service or scheduler is required. A table suffices; use JSON or CSV only if multiple tools need the same data. Pin the source take and its offset on the edit timeline, cut revision, frame rate and time origin. Then keep one row per beat:

| Beat / line | Start–end in cut | Shot and visible action | Sound / sync point | Note |
| --- | --- | --- | --- | --- |
| Example / `ln-020` | `00:01.500–00:02.250` | `sh-020`: shadow appears; puppy looks before jumping | `cue-020`: accent on reveal; separate landing cue | Illustrative timing only; measure the accepted take. |

If a sound or pose hits a particular frame, include that frame or a precise timecode alongside the cue ID. Record whether a cue is locked, provisional or intentionally absent. Keep the same IDs through revisions. For a picture-only pass, verify duration, frame rate, and sync against the source; when the same encoded audio is copied, compare its packet checksum or demuxed stream rather than relying on listening alone. Re-render only changed shots if the resulting integrated cut still passes.

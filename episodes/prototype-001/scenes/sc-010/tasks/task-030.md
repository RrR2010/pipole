# sc-010/task-030

- Owner: Dialogue and sound director, covering music
- Commissioning and reviewing role: Business director
- Inputs: [prototype brief](../../../brief.md) and [scene brief](../brief.md).
- Budget: no external spend. Design work only.
- Owned output: this file.
- Deliverable: Specify performance, sound cues and pauses, a zero-spend scratch audio plan, and whether a cue or silence serves the scene. Make the timing handoff explicit.

## Sound and music handoff

Revision: v001, prepared for the business director and the animatic executor. Use the [story handoff](task-010.md) for exact words and the integrated scene brief for final timing. The cue times below are provisional anchors for a 20-second cut. Attach contact effects to the visible contact frame if blocking moves.

| Time | Audible or captioned event | Editing intent |
| --- | --- | --- |
| 0.00–5.00 | At most two low, dry paw contacts at visible footfalls. Keep the setting quiet. | Let the audience look around and recognize the duo. |
| 5.00–11.00 | One short contact on the test step. Present the child's approved line in its own slot. The puppy's head tilt can play with silence. | The footfall signals the test. The shadow stays silent so the visible relationship carries the discovery. |
| 11.00–16.00 | If the story asks a question, protect at least 1.5 seconds of quiet after it. Add one soft contact when the puppy lands or steps in the second test. | Give younger viewers time to look or answer. Land the sound with the action. |
| 16.00–20.00 | Favor a single soft exhale, tiny nonverbal huff, or a quiet landing if the final picture calls for it. Let the child's closing line finish clearly. | The puppy's reaction delivers the joke. Leave a clean tail for the cut. |

Performance prompt for the child's scratch read: “Fale baixo, como quem acabou de perceber uma coisa engraçada. Dê espaço para olhar antes de continuar.” Puppy vocalizations are optional and purely canine. Keep music silent in the baseline to test puppy acting and shadow readability. A separate brief could later try a tiny nonvocal accent after the discovery and outside any speech.

### Zero-spend execution

- Use the approved PT-BR text as a timed caption layer for this cut. No local speech CLI was found in the environment. Keep each caption in its planned speech slot and leave the response hold empty. A locally recorded scratch read can replace captions only in the timing workflow, using the same slots and measuring actual duration.
- Build a 20-second PCM reference stem with the command below. Use the Python standard library for any scratch contact effects. Place a 60–100 ms decaying noise pulse at the sample index of each visible contact. Keep the amplitude subtle and save as a separate mono WAV. Use silence for the puppy voice track if the available source is unapproved. Record the scratch effects as locally synthesized, with no third-party inputs.
- Export audio at 48 kHz, with sample zero aligned to the first output frame. For the proposed 24 fps edit, each frame is 2,000 samples. Keep dialogue, effects, and any future music independently editable. The accepted preview should show clear captions or audible child lines, a readable response hold, no spoken puppy lines, and contact events within one picture frame of the associated movement.
- The executor returns cue IDs, timestamps and the editable source or generation commands alongside the preview. Validating an ElevenLabs take and its provenance remains a separate production check.

```sh
ffmpeg -hide_banner -f lavfi -i anullsrc=r=48000:cl=mono -t 20 -c:a pcm_s16le scratch-reference.wav
ffprobe -v error -show_entries stream=codec_name,sample_rate:format=duration -of compact scratch-reference.wav
```

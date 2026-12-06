# Music production

The music director owns Pipolê's musical identity and approves every production cue. Choose silence, a motif, a refrain or a song according to the beat. For short instrumental cues, start with an original, editable motif. Use it to test a musical punctuation, a discovery accent, and a version that leaves room for dialogue. A song with lyrics and sung performance is a distinct creative commission.

## Tool choices

| Route | Use it for | Source and review output |
| --- | --- | --- |
| Python standard library and FFmpeg | First choice for repeatable short cues with simple synthesized timbres. Use an approved note and rhythm pattern, exact start and duration, optional seeded variation, and export clean WAV at 48 kHz. FFmpeg handles technical processing and checks. | Versioned note and timing data, parameter values, renderer revision, and a WAV or separate instrument stems when editing needs them. |
| MIDI and FluidSynth with an approved SoundFont | Next step when instrumental color is limiting. Render editable notes via a versioned instrument bank. | MIDI and render configuration, SoundFont version and license record, and WAV stems. The shared FluidSynth library is present in the current Work image. The CLI is absent and the rendering path remains to be tested. |
| LMMS | Optional desktop authoring when a human wants to shape the melody or arrangement on a musical timeline. | Editable session and approved WAV exports. Pin the version and any samples or instruments used. |
| Suno or another generative music service | Explore a sung refrain or compare arrangements when the music brief calls for it. Keep exploratory references distinct from release-ready cues in their rights record. | Record service, model if available, generation date, plan, source and terms, permitted download provenance, and the exact audio approved for use. |

Under the [current Suno terms](https://suno.com/terms), Basic output is limited to personal, non-commercial use. Commercial use requires an eligible output and a permitted download. The [upgrade guidance](https://help.suno.com/en/articles/2425729) says an upgrade does not grant general retroactive rights to free-plan generations. Check specific track eligibility before including generated music in a release. Check sample or SoundFont rights independently of the license of the software that renders them.

## Handoff to editing

1. The music director gets the approved action or cut timing, reference dialogue, and the purpose of the cue. Identify cue entry, accent and end, or the intended space for speech and audience participation.
2. The executor delivers a short original motif or arrangement with its editable source. Produce a variation only if it tests a useful change, such as a shorter ending or a lighter texture under speech. Record the motif and cue IDs, versions, tempo or timing, inputs, rights, and output location.
3. Music direction checks identity, timing and reuse. Editing reviews the cue against the dialogue and cut, then pins the accepted WAVs in the manifest. Music and dialogue remain separate stems for revision.

The local smoke check rendered a one-second synthesized note sequence as 48 kHz PCM WAV with Python. Two renditions matched byte for byte and ffprobe verified the codec, duration and sample rate. This confirms basic repeatable export in Work. Timbre, mix and creative quality are checks for an actual scene.

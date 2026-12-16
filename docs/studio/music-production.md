# Music production

The music director owns Pipolê's musical identity and approves every production cue. Start with an original, editable motif for short instrumental cues. Use it to test a musical punctuation, a discovery accent, and a version that leaves room for dialogue. For a new Pipolê episode, the song is the story deliverable and the timing source for picture. Underscore and effects still have their own cues.

## Musical stories

Write an original story a preschooler can follow through actions and the sung words. Use one simple goal, an attempt that changes what happens, and a payoff. Keep the backyard and prototype cast available for low-cost tests. Use a topic that gives the characters something funny or touching to do; the shadow theme is an existing episode, not a requirement for the next proof.

**Two review scales.** First test a 15–25-second rough sung hook at intended speed before committing to a full arrangement. Listen once and check whether someone can sing back the title phrase and keep time without reading. Then test an economical story-song of roughly 60–80 seconds: quick intro, verse that sets up the action, recurring chorus, second verse that turns or completes the action, chorus again, brief sung ending. Length is a starting point, not a quota. A child-viewing test, if available with appropriate permission, is stronger evidence than an adult review. Do not claim either test happened if it has not.

**A singable hook.** Repeat the same small melodic shape and title words; prefer everyday PT-BR and a comfortable range. Put natural word stress on strong beats, leave room to breathe and keep consonant clusters out of fast runs. Try a small call-and-response, a clap or an animal sound that children can copy. Let the accompaniment and acting supply the energy instead of racing through the words. Keep the sung story intelligible on phone speakers without captions or effects. The puppy can contribute a bark, squeak a toy or answer with a gesture; it does not need a spoken or sung line.

**Song → edit → picture.** Music delivers the playable scratch and a map of verse, chorus, bar/beat and lyric events. Editing adds timecodes for reveals, gestures, effects and cuts. Use short shots to move through searches, guesses and reactions, but hold the hook gesture or payoff long enough to copy or understand. Accent a strong beat only if it supports something visible. Test whether the story is comprehensible with the screen off and whether the main actions read with the sound off. Keep vocals, accompaniment and effects separable. After the song locks, visual can improve the picture without buying another take. See the [shared timing contract](audio-first-production.md#minimal-beat-map-contract).

**First candidate, uncommissioned: “Quá, Quá, Cadê?”** Pipolê and his puppy look for a yellow toy duck in the backyard. They check a pot and under the bench. A squeak answers the chorus from inside a boot; the puppy tips it over, the duck rolls out, and they end by playing along with the toy. A change in the last refrain resolves the question. Test the short hook before investing in a full arrangement, new assets or animation:

> Quá, quá! Cadê?  
> Quá, quá! Não tá lá!  
> Quá, quá! Ouvi!  
> Quem faz quá, quá, quá?

Final response: change “Cadê?” to “Achei!” and let the duck answer on the same beat. This is an original lyric sketch, not yet an approved melody or episode.

## Tool choices

| Route | Use it for | Source and review output |
| --- | --- | --- |
| Python standard library and FFmpeg | First choice for repeatable short cues with simple synthesized timbres. Use an approved note and rhythm pattern, exact start and duration, optional seeded variation, and export clean WAV at 48 kHz. FFmpeg handles technical processing and checks. | Versioned note and timing data, parameter values, renderer revision, and a WAV or separate instrument stems when editing needs them. |
| MIDI and FluidSynth with an approved SoundFont | Next step when instrumental color is limiting. Render editable notes via a versioned instrument bank. | MIDI and render configuration, SoundFont version and license record, and WAV stems. The shared FluidSynth library is present in the current Work image. The CLI is absent and the rendering path remains to be tested. |
| LMMS | Optional desktop authoring when a human wants to shape the melody or arrangement on a musical timeline. | Editable session and approved WAV exports. Pin the version and any samples or instruments used. |
| Suno or another generative music service | Explore a sung refrain or compare arrangements when the music brief calls for it. Keep exploratory references distinct from release-ready cues in their rights record. | Record service, model if available, generation date, plan, source and terms, permitted download provenance, and the exact audio approved for use. |

Under the [current Suno terms](https://suno.com/terms), Basic output is limited to personal, non-commercial use. Commercial use requires an eligible output and a permitted download. The [upgrade guidance](https://help.suno.com/en/articles/2425729) says an upgrade does not grant general retroactive rights to free-plan generations. Check specific track eligibility before including generated music in a release. Check sample or SoundFont rights independently of the license of the software that renders them.

## Handoff to editing

1. For a musical story, music provides the scratch take and editing works from it. For an incidental cue, music gets the approved action or cut timing, reference dialogue, and purpose. Identify cue entry, accent and end, or the intended space for speech and audience participation.
2. The executor delivers a short original motif or arrangement with its editable source. Produce a variation only if it tests a useful change, such as a shorter ending or a lighter texture under speech. Record the motif and cue IDs, versions, tempo or timing, inputs, rights, and output location.
3. Music direction checks identity, timing and reuse. Editing reviews the cue against the dialogue and cut, then pins the accepted WAVs in the manifest. Music and dialogue remain separate stems for revision.

The local smoke check rendered a one-second synthesized note sequence as 48 kHz PCM WAV with Python. Two renditions matched byte for byte and ffprobe verified the codec, duration and sample rate. This confirms basic repeatable export in Work. Timbre, mix and creative quality are checks for an actual scene.

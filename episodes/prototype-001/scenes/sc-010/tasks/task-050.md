# sc-010/task-050

- Owner: scratch audio executor. Reviewers: sound director and business director.
- Inputs: story [task-010](task-010.md), audio [task-030](task-030.md), and [scene brief](../brief.md).
- Deliverable: Original repeatable Python scratch audio source and PT-BR subtitle file only. Output a 20-second, 48 kHz WAV with timed canine and movement approximations. Keep rendered media in scratch. Use the approved story line IDs and timing anchors. Speech is optional scratch if a clearly suitable local voice exists.
- Budget: no external spend.

## Delivery v002

- Editable sources: [scratch effects generator](../build_scratch_audio.py) and [PT-BR dialogue timing](../scratch_dialogue.srt).
- Contact cues: sfx-030 at the side hop landing key (8.083 s) and sfx-040 at 15.25 s. Setup is silent. Optional nonverbal play-bow huff sfx-050 at 17.50 s is included as a quiet scratch texture.
- Dialogue slots: ln-010 from 5.80 to 7.50 s and ln-020 from 11.20 to 13.00 s. The 13.00–14.50 s pause is quiet. The captions represent dialogue in this scratch cut.
- Reproduce from the repository root: `python3 episodes/prototype-001/scenes/sc-010/build_scratch_audio.py /mnt/data/pipole-proto/scratch_effects.wav`.
- Evidence: ffprobe confirmed 20.000 s, mono PCM S16LE, and 48,000 Hz. Independent runs matched byte for byte. Dialogue slots and response hold contain silence on the effect stem. ffprobe identified the subtitle file as SubRip.
- Provenance and spend: original locally synthesized noise and sine pulses, no external inputs or paid usage. To validate in assembly: contact synchronization and perceived loudness against the visual proxy. Reviewer handoff: dialogue and sound director and business director.

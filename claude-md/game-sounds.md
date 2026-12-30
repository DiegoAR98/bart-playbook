# Game sounds: working rules

Put this in the game repo's `CLAUDE.md`. Background: [docs/game-sounds.md](../docs/game-sounds.md).

## Sound effects: generate one, measure it, prove it in the game

When I ask for new or better sounds, generate them with `<the generative audio tool>`, not with synthesized placeholders.

1. **Inventory.** List the sounds the game plays: name, file, length, format, which are placeholders, and how the game finds each file. Check whether a generator or build step writes those files and whether it overwrites existing ones.
2. **Style.** Before the first sound, ask me once for the set's character in words, dry or with room sound (default dry), and the model. Use the same style line in every prompt of the set.
3. **Money.** Signing in is mine. Quote every generation first and show the cost, the worst case and who pays. Run without asking only inside spending limits I set; past them, ask.
4. **Pilot.** Generate one sound and let me hear it before quoting the next. For three or more similar sounds, reuse the approved pilot's prompt with only the subject changed.
5. **Measure.** For each file report length, peak, clipping, silence at both ends and loudness. Flag a quiet file and a silent lead-in over `<0.05 s>`. Say that the numbers cannot tell whether it sounds right.
6. **Fix locally.** Trim silence, bring the peak to about `<-3 dBFS>`, add a short fade. Save under a new name; keep the original and its provenance in `<generated assets folder>`, outside the game's assets.
7. **Replace in place.** Write the kept sound to the placeholder's own path and name, in the format the game already uses, so references and import settings keep working.
8. **Prove.** Run `<the audio tests>`, then open the game on `<game scene>` so I can trigger the sound and listen.

## Never

- Never spend credits without a quote I have seen, and never sign in or accept terms for me.
- Never say a sound is good. Report what was measured; whether it sounds right is mine to say.
- Never write into the game's asset folder before I keep a sound.
- Never commit or push the result without my word.

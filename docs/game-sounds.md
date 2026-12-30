# Game sounds with Claude Code and a generative audio model

How I replace placeholder sound effects in a game with generated ones when Claude Code does the work. I pay per sound, so the process is built to spend little, to keep me deciding by ear, and to end with the sound playing in the real game.

The paste-ready version of these rules is in [`claude-md/game-sounds.md`](../claude-md/game-sounds.md). The wider project setup is in [game-dev.md](game-dev.md).

## The idea

A model cannot hear. It can measure a sound file (length, peak, silence, loudness) and it can make sure the file is wired into the game, but whether a sound is right is mine to say. So the loop is: find out what the game plays, agree on one style, generate one sound, measure it, let me hear it, fix what is cheap to fix locally, put it in the game, and let me hear it there.

## Step by step

**Inventory first.** Before anything is generated, Claude lists what the game plays today: each sound's name, its file, its length and format, which are placeholders, and how the game finds the file (by path, by name, by a cue asset). It also checks whether any generator or build step writes those files, and whether that step overwrites a file that already exists.

**One style for the set.** Sounds made one at a time drift apart. Before the first one, I choose the character in words (for example "realistic wooden Foley"), dry or with room sound (dry suits most game sounds, the game adds its own space), and the model. Every prompt in the set then carries the same style line and only the subject changes.

**Money stays mine.** Signing in to the service is my step. Every generation is priced first with a free quote, and Claude shows the cost, the worst case and which account pays before it runs. It runs without asking only inside spending limits I set myself; past them it asks.

**One sound first.** The first sound is a pilot. I hear it before the next is quoted, so a wrong direction costs one sound, not the set. Three or more similar sounds are a batch: the approved pilot's prompt is reused with only the subject changed.

**Measure every result.** For each file Claude reports length, peak level, clipping, silence at the start and at the end, and loudness. Two defects are common: output that is far too quiet, and a silent lead-in that makes a one-shot sound land late. It says plainly that the numbers cannot tell whether the sound is good.

**Fix cheap things locally.** Trimming silence, raising the level to a sane peak and adding a short fade cost nothing and need no new generation. The edited file is saved under a new name; the original and a record of where it came from are kept outside the game's asset folder.

**Replace in place.** The new sound goes into the game at the same path and name as the placeholder, in a format the game already uses, so every reference and import setting keeps working and no code changes.

**Prove it in the game.** Claude runs the game's audio tests, then opens the game for me. I trigger the sound myself and listen. A sound that is fine in a preview and wrong in the game is wrong.

**Commit on my word.** Nothing is committed until I say the sounds are kept.

## What went wrong before this

- A sound that measured fine was 20 dB too quiet in the game. Now the level is checked and fixed before I listen.
- A silent tail doubled a short sound's length. Now both ends are trimmed.
- Asking for the whole set at once would have multiplied a wrong style. The pilot catches it for the price of one sound.

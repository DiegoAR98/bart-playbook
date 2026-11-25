# Lessons

Short write-ups of real failures. Each one covers what happened, how it showed up, the root cause and the fix. All of them are told without the systems they happened on.

## Planned

- **The run that quit after 3 of its 45 minutes.** A headless model has no clock, so "you have about 45 minutes" meant nothing to it. The fix: give it start and stop times and have it check `date` before each item.
- **Git Bash rewrote `origin/main:path`.** On Windows, Git Bash's path conversion turned a `git show <rev>:<path>` argument into a Windows path list. The fix: `MSYS2_ARG_CONV_EXCL`.
- **A push race between a scheduled job and a live session.** Both pushed to the same branch at the same moment, and the job's push was rejected. The fix: keep the commit and re-run the finish step.
- **An auto-commit hook pushed more than the page.** `git add -A` swept a whole dropped-in folder into the remote.
- **A state file was silently reset.** The parser expected bare JSON, but the file was Markdown wrapped around a JSON block.
- **`--push` never shifted its argument.** The option parser looped forever, so every scheduled run would have hung until its time limit.

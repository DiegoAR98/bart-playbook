# Lessons

Short write-ups of real failures, told without the systems they happened on.

| Lesson | One-line summary |
|---|---|
| [The run that quit early](headless-run-has-no-clock.md) | A headless model has no clock, so give it a deadline and have it check the time. |
| [Git Bash rewrote an argument](git-bash-rewrote-a-git-argument.md) | `origin/main:path` reached git as a Windows path list. |
| [A push race](push-race-with-a-live-session.md) | A scheduled job and a live session pushed to the same branch. |
| [An auto-commit swept a folder](auto-commit-swept-a-folder.md) | `git add -A` in a hook pushed far more than the page. |
| [A state file was reset](state-file-silently-reset.md) | A parse failure was treated as "no state yet". |
| [An option that never shifted](option-parser-never-shifted.md) | `--push` looped forever, and dry runs never reached it. |
| [A sync hook failed silently](sync-hook-failed-silently.md) | A rebase conflict stopped all pushes for two weeks without a word. |
| [A settings sync that never ran](settings-sync-never-ran-on-windows.md) | A Git Bash path inside inline Python, with the error thrown away. |
| [Git output read as cp1252](windows-python-read-git-as-cp1252.md) | One non-ASCII byte in a commit message crashed the scan. |
| [Grouped repos were never scanned](scan-skipped-grouped-repos.md) | The comment said "look one level down"; the code skipped the folder. |

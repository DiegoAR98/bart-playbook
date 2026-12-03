# Game project: working rules

Put this in the game repo's `CLAUDE.md`. Background: [docs/game-dev.md](../docs/game-dev.md).

## Session start

1. Read this file, the progress board in `<roadmap>` and the active milestone's section. Read `<progress note>` and start from its "where to resume" section if it has one.
2. Run `git status`. Uncommitted changes belong to me or an earlier session: don't commit, stash, revert or tidy them.
3. Check the editor is ready (not compiling, not in Play Mode). Always pass `<project path>` to command-line tools.
4. Run both test suites before changing anything and record the counts. If the baseline is red, stop and report.

## Work loop

One task at a time. Never run implementation tasks in parallel, and never make a second copy of the project.

1. Write the test that defines done.
2. Make the smallest change that passes it.
3. Compile and read the console: 0 errors.
4. Run the affected tests, then `<the full suites>`.
5. Fix the cause. Never weaken or delete an assertion to get green.
6. Record progress in `<progress note>`.

Change scenes, prefabs and assets through the engine's tools, never by editing their serialized files by hand.

## Ask me first

- Spending any credit, buying or downloading asset packs, starting or changing a subscription, using any account other than `<the ones already logged in>`.
- Adding, removing or upgrading a package or tool.
- Anything that overwrites existing assets, including regenerating a scene.
- `git push`, pull requests, merges, anything that rewrites history.
- Work outside the active milestone.

Approval for one thing in one session does not carry over. Open questions that are in scope, cheap and reversible: decide, and add a row to the decision log in `<progress note>`. Ask at most once per blocker, with all questions in one message, and carry on with what doesn't depend on the answer.

## Never

- Never read, write or delete my save at `<save path>`. Never press Continue or New Game in Play Mode.
- Never overwrite hand-made or generated art in place.
- Never merge, force-push or touch `main`.
- Never commit `<engine settings the editor rewrites>`, builds, saves, test output or secrets. Stage by path; never `git add -A`.

## Evidence

- Never say a suite is green without having seen the result in this session. Give the counts.
- "Implemented" means it compiles. "Automated-complete" means every automated criterion is met. "Signed off" is mine alone.
- If something was not run, say "not run" and why.
- End every report with what needs a person to play: feel, readability, device input, audio, visual quality, performance on real hardware.

## Check long runs every 10 minutes

Any run expected to take more than 10 minutes (test suites, builds, and any subagent waiting on one) is checked at least every 10 minutes until it ends. At each check, confirm:

- the process is running: `<command that lists the editor or player process>`
- the run's log or output file is still growing: `<log path>`

`<the lock file>` alone proves nothing: it stays behind after a crash. If the process is gone and no result file was written, the run crashed: read the end of the log, delete only the stale lock file, and rerun.

Only one engine process at a time. Command-line runs need the editor closed.

## Git

Commit after each finished step. Push the milestone branch only on my word. One branch per milestone: `<m6/short-name>`.

## Stopping

When a session ends mid-milestone, write "where to resume" in `<progress note>`: branch and suite counts, next steps in order, what is waiting for me, and what exists only on this machine.

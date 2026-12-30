# Building a game with Claude Code

How I run a long game project (a first-person survival game in Unity) where Claude Code does the implementation and I own the direction, the money and the playtest. The same setup has carried the project through six milestones. Most of it applies to any engine.

The paste-ready version of these rules is in [`claude-md/game-project.md`](../claude-md/game-project.md). Hand and weapon animations have their own page: [game-animation.md](game-animation.md). So do sound effects: [game-sounds.md](game-sounds.md).

## The idea

A game is too big for one conversation, and a model forgets everything between sessions. So the project's state lives in documents in the repo, the work is cut into small tasks that each prove themselves with tests, and a few things stay with me no matter what: spending, pushing, and saying "this is good".

## Documents that drive the work

| Document | What it is for |
|---|---|
| Design document | The source of truth for what the game is. Each system carries a status tag (designed, implemented, verified). |
| Roadmap with a progress board | Milestones in order, each with scope, exclusions and a definition of done. |
| Agent rules | What Claude may do alone, what needs my approval, how to verify, how to report. |
| Progress note per milestone | Step status, test counts, a decision log, things found but not done, and a "where to resume" section. |
| Report per milestone | What was delivered against the plan, with the evidence. |
| Manual playtest checklist | Everything automation cannot judge, as rows with expected results. |

At the start of a session Claude reads the rules, the progress board and the active milestone, then checks the workspace: uncommitted changes (not its to tidy), the editor's state, and both test suites **before** changing anything. It does not build on a red baseline.

## The loop for one task

1. Write the test that defines done.
2. Make the smallest change that passes it: rules as plain code first, then the scene adapter, then the view.
3. Compile and read the console.
4. Run the affected tests, then the full suites.
5. Fix causes. Never weaken an assertion to get green.
6. Review the diff: every changed line traces to the task.
7. Record progress in the milestone's note.

A task touches one concern and can be finished and verified in one sitting.

## One milestone, many agents

For a milestone I use a plan and a team of short-lived agents, one task at a time:

- **Plan:** written by the planning model at low effort from the design document. Each task names its files, its interfaces and the tests that prove it.
- **Implementer:** a fresh agent per task on the mid-size model. It sees only its task, not the session's history.
- **Reviewer:** a fresh agent on the strongest model at high effort. It gets the task, the implementer's report and the diff, and checks both "does it meet the spec" and "is the code sound".
- **Fix rounds:** findings go back to the implementer, and a scoped re-review follows each round.
- **Ledger:** a file that records every finished task and its commits. When the conversation is summarised, the ledger and `git log` are the truth, not the model's recollection.
- **Whole-branch review** at the end, then the milestone report.

**One at a time.** There is one editor and one project folder, so two implementers would fight over them. I do not run tasks in parallel or make a second copy of the project.

**What it costs.** Every task runs both full suites and gets its own review. That is thorough and it burns usage fast. On a tight budget, shorten the cycle (affected tests per task, full suites per step) and say so in the progress note.

## What Claude decides and what I decide

Claude may, inside the active milestone: write code, data assets, prefabs and scenes through the engine's tooling (never by hand-editing its serialized files), run tests and local builds, and settle open questions that are in scope, cheap and reversible.

Claude asks first for:

- spending any credit, buying or downloading an asset pack, changing a subscription
- adding, removing or upgrading a package or tool
- anything that overwrites assets, such as regenerating a scene
- pushing, opening a pull request, merging, or anything that rewrites history
- anything outside the milestone's scope
- weakening or deleting an existing test

Approval for one thing in one session does not carry to the next.

**Open questions don't stop the work.** If the documents answer it, follow them. If there is a documented default, use it. If it is open, in scope and reversible, Claude decides and adds a row to the decision log: what, the options, why, and how to undo it. If it is costly, irreversible or changes the game's design, it asks once, with every question in one message, and carries on with whatever does not depend on the answer.

## Words that mean something

Reports use fixed words, each with a minimum of evidence:

| Word | Means |
|---|---|
| Implemented | The code exists and compiles. |
| Automated tests pass | The named suites passed **in this session**, with counts. |
| Build verified | The build succeeded and the executable ran. |
| Automated-complete | Every automated criterion of the milestone is met. |
| Needs human playtest | Automation cannot judge it. |
| Signed off | I played it and accepted it. Only I can say this. |

Claude never says a suite is green without having seen the result, and never reports a result from memory of an earlier session. If something was not run, the report says "not run" and why.

Every report ends with what needs a person: feel (movement, timing, recoil), readability, real device input, audio, visual quality, pacing and fun, performance on real hardware.

## Protecting what is mine

- **My save file.** Claude never reads, writes or deletes it, and never presses Continue or New Game in Play Mode. Tests use their own save folder, and the game has a switch that stops automatic saves during tests.
- **Uncommitted changes.** They belong to me or an earlier session. Work on top of them; never stash, revert or bundle them into a commit.
- **Hand-made and generated art.** Never overwritten in place. Generators only create what is missing; a full regeneration needs my word.
- **Engine settings churn.** The editor rewrites a few settings files on its own. They stay out of commits.
- **Paid things.** No purchases, no new accounts, no subscriptions.

## Long runs

A full Play Mode suite or a player build takes longer than ten minutes, and the editor sometimes crashes halfway. The rule: any run over ten minutes is checked every ten minutes until it ends. Each check confirms the run is really alive:

- the editor or player **process** is running
- the run's log or output file is still growing

A lock file proves nothing, because it stays behind after a crash. If the process is gone and no result file was written, the run crashed: read the end of the log, remove only the stale lock file, and run again. When a subagent owns the run, the lead agent still does this check.

Only one engine process runs at a time. Command-line runs need the editor closed.

## Git

- Commit after each finished step, staging **by path**. Never `git add -A` at the root: it sweeps in settings churn, test output and scratch files.
- Push once per milestone, on my word. One branch per milestone.
- Claude never merges, never force-pushes and never touches `main`.
- Builds, saves, raw downloads and secrets never go in.

## Stopping and resuming

When a session ends mid-milestone, Claude writes a "where to resume" section in the progress note and pushes it: the state (branch, suite counts), the next steps in order, what is waiting for me, and what exists only on my machine (the ledger is not in git). The next session starts from that note, not from memory.

## Things the engine taught us

- The editor can open on an empty, untitled scene and look like the project is blank. Open the game's scene file.
- With two editors open, command-line tools talk to whichever they find first. Always pass the project path.
- A second Play Mode test run in the same script domain can report "no tests found". Request a script reload first.
- The order of objects returned by a scene search changes between runs. Tests must pick objects deterministically or they flake.
- Read test failures from the result file. The command-line status is not always right.
- Large quoted code in a shell heredoc breaks. Write it to a file and pass the file.
- A world that is streamed in at run time looks almost empty in the editor. Press Play before judging it.

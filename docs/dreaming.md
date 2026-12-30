# Dreaming: scheduled consolidation of the vault

> Status: the scripts are not published yet. They will be once the job has a few weeks of runs labeled Pass/Fail.

Once a day, a headless Claude Code run reads the new commits in my repos and updates the matching pages in my notes vault. Scripts decide what it reads and whether its edits are kept. The model only does the writing in the middle. This repo is named after this job.

## Why

The [vault](memory-vault.md) is Claude's long-term memory. It only changes when a session writes to it, but the code changes all the time, much of it by other people. A project page that was right last month quietly stops being right.

Dreaming is the offline pass that closes that gap. Work happens during the day. Later, a separate run consolidates it into the vault. The goal: when I open a project page after a week of merges, it describes the code as it is now.

The things I count as failure, even if the run "works":

- a secret lands in the vault, which is pushed to a remote
- my uncommitted work in a repo gets disturbed
- the page gives a reason for a change that no commit stated
- a run overwrites something I wrote that evening
- the job stops working and nobody notices

## The flow

```mermaid
flowchart TD
    S[Daily scheduled task] --> B[begin: throwaway worktree + gather script]
    B --> N{New commits or weekly export?}
    N -- no --> F
    N -- yes --> M[Model: edit vault pages in the worktree]
    M --> F[finish: gates]
    F -- blocker --> X[No commit, no push]
    F -- pass --> C[Update baselines, one commit]
    C --> G[Gates again on the commit]
    G -- blocker --> X2[No push]
    G -- pass --> R[Rebase on latest vault]
    R -- conflict --> X2
    R -- clean --> P[Push]
```

On a day with no edits, `finish` has nothing to commit and only cleans up.

## What a run does

1. **Worktree.** It fetches the vault and creates a fresh git worktree from the remote branch, outside my live checkout.
2. **Gather (no model).** A Python script writes a JSON bundle: for each repo, the commits since that repo's baseline, with hash, date, author, subject and changed file names.
3. **Consolidate (model).** One headless `claude -p` call, on the mid-size model at medium effort. It reads the bundle and the real diffs, rewrites each page's "current structure" section (about 150 lines at most), and appends a dated log entry that cites hashes.
4. **Report (model).** The model runs the gate script on its own edits, fixes what it caused, and appends a dated entry to a run log in the vault: repos covered, pages changed, warnings, repos it could not fetch, and anything I should look at.
5. **Finish (no model).** A shell script runs the gates again, updates the state file, makes one commit, rebases and pushes.

The report is written before the commit, so it cannot say whether the push worked. Only the run's own log shows that.

How the gather script finds repos:

- It reads the integration branch (`main`, `master` or `develop`), whatever branch happens to be checked out.
- A folder without `.git` is treated as a group of repos and scanned one level down, keyed like `Group/service-api`.
- Linked worktrees are skipped, and so is a second clone of the same origin URL.
- A `.git` folder that git does not recognise as a repo (an empty one, say) is skipped, and so is anything on a short exclude list.
- A repo with no baseline yet starts about 45 days back.
- If `git fetch` fails, it uses the cached refs and marks the repo stale.

## Isolation and permissions

The model works unattended, so the rules are not left to the prompt.

- **Throwaway worktree.** All edits happen there, and nothing reaches the vault until the gates pass. If the model is killed midway, its edits so far still go through the gates and can be pushed. Repos it did not list as done are retried.
- **Deny rules.** The headless call may not edit the live vault or the repos, run `git commit` or `git push`, or use the vault's MCP tools (those point at the live copy).
- **Repos are read-only.** The scripts only fetch. No pull, checkout or stash.
- **One commit per run,** made by the script. It is easy to read and easy to revert.
- **Live edits win.** If the rebase conflicts with something I wrote, it is aborted, nothing is pushed, and the commit stays in the worktree for me.
- **No auth prompts.** Git is told never to ask, so an expired login fails instead of hanging.
- **Token outside the repo.** The unattended sign-in uses a local token file outside the repo, passed only to the model step.

Deny rules are guard rails, not a sandbox. The gates behind them are what I rely on.

## The scripted gates

| Check | Result | What it catches |
|---|---|---|
| Secret scan of every changed file | Blocks | Password and key assignments, common token formats, credentials inside URLs |
| Protected paths | Blocks | A credentials note, scratch files, `CLAUDE.md`, and the vault's `agent/` folder apart from the state file and run reports |
| Regression questions | Blocks | A known fact that disappeared from the vault |
| Broken `[[wikilinks]]` | Warns | A link to a page that does not exist |
| Lint | Warns | Duplicate page titles, pages over 120 KB, feature pages without frontmatter |

**Regression questions** are a small eval written as code. A file in the vault holds 20 questions with 31 literal strings. Every string must still appear somewhere in the vault after the run. An invented example:

```
1. Which branch does billing-api release from?
   - Answer: `main`, after a manual approval.
   - Must contain: releases from `main` || manual approval
```

The run is not allowed to edit this file, so it cannot weaken the test it is graded by. The check is narrow: it shows a fact was not deleted, not that the page around it is right.

One rule has no script behind it: never state a "why" that no commit gives. It lives in the prompt, and only a human reader can catch it.

## Progress tracking

Each repo has a baseline: the last commit the run counts as consolidated. They are stored in a state file in the vault.

- The model appends a repo's name to `.dream/done.txt` only after finishing it.
- Only listed repos move their baseline, to the tip of the range that was gathered. The rest are retried next run.
- The state file is part of the same commit as the pages. If the push fails, no baseline moves.

This matters because a run can run out of time. The first run faced a backlog of about 1,000 commits and needed several runs to clear it. Repos with the fewest new commits go first, so small ones are not stuck behind a big one.

A big backlog is also cut into batches. Each run gathers at most 40 commits per repo, the oldest first, and the bundle records how many are left for later runs. The model reads the diff of each one instead of skimming subjects.

"Done" is the model's claim, so the finish script checks it. A repo only counts as done if the run's page edits, outside the run-report folder, cite at least one of that repo's commit hashes from the bundle. Otherwise the claim is rejected with a warning and the baseline stays put. That catches a repo marked done with no page touched. It does not prove the page is right: with very large backlogs the model once marked a repo done after reading only commit subjects. That is still for human labeling to catch.

## Scheduling and limits

- A Windows scheduled task runs it daily, while I am logged on. A missed start runs when the PC is back, and a second instance is ignored.
- The model is told its start time and to stop taking new repos after 35 minutes. It is killed at 60. The task itself is capped at 2 hours.
- If no repo has new commits, the model step is skipped, except on the weekly export day.
- Every run writes its own log, ending in `OK` or `FAIL`.
- A supervised mode limits the run to named repos and skips the push.

## What gets evaluated

The thing under test is the model's page edits. A passing gate only says nothing forbidden happened. Whether the page is accurate is a human call: the plan is to label each run's edits Pass or Fail by reading the diff against the commits. I haven't labeled enough runs yet to report a pass rate. The method is in [evals](evals.md): look at real outputs first, then write binary checks for the failures that keep showing up.

The same job does one more thing. Once a week it exports the last seven days of my Claude Code sessions for error analysis. Secrets are redacted by pattern, which is best effort, so the export stays on my machine. Only the headline counts and file paths go into the run log.

## Sharp edges

All of these happened.

| What happened | Fix or lesson |
|---|---|
| The model used about 3 of the 45 minutes it had then, and stopped. It has no clock. | Give it start and stop times and tell it to check `date` before each repo. |
| `finish --push` looped forever because one option never consumed its argument. | Test the unattended path end to end before scheduling it. |
| Commits that landed on the vault during a run were counted as the run's own edits, so the gates blocked it. | Diff from the merge base (three dots, not two). |
| The state file is Markdown around a JSON block. One script crashed on it, another silently reset every baseline. | Parse the block. Never fall back to "empty" for state. |
| Repos inside group folders were never scanned, though a code comment said they were. | Check the list of repos a run actually covers. |
| Git Bash rewrote `git show origin/main:path` as if it were a Windows path list. | Exclude revision arguments from path conversion. |
| A commit message outside cp1252 crashed the scan on Windows. | Decode git output as UTF-8. |
| A folder name with a space broke the changed-file list, and a deep path exceeded the Windows length limit. | Read relative paths and enable `core.longpaths`. |
| A live write landed just before the push, and the push lost the race. | The commit is kept. Run `finish --push` again. |
| The interactive login expires after a while. | Use a long-lived token for unattended runs. |
| The model step hit a usage limit and did nothing. The run still ended `OK`. | The wrapper now keeps the model step's exit code. If it is not 0, the run ends `FAIL` and nothing is pushed. Any edits are committed in the worktree for me to review. |
| One page grew from 242 KB to 283 KB in a month while warnings flagged it. | Warnings get ignored. If a limit matters, make it block or give it its own task. |

## What it does not do yet

My design was bigger than what runs today. It had one agent per project, a separate sceptical verifier agent and consolidation of session logs. What runs is one model call, scripts around it, and commits as the only source for page edits. I will add the rest when labeled failures show that it is needed.

# Dreaming: scheduled consolidation of the vault

> Status: outline. To be published once it has a few weeks of runs labeled Pass/Fail.

## Outline

- **What it does:** a daily headless run reads the new commits in your repos and updates the matching vault pages.
- **Isolation:** the run works in a throwaway git worktree, never in the live checkout.
- **Scripted gates before anything is committed:**
  - a secret scan
  - protected paths the run may not touch
  - regression questions: facts that must still be in the vault after the run
  - lint for broken links and oversized pages
- **One commit per run.** Rebase onto the latest vault, and the live edit wins on conflict.
- **Progress tracking:** only repos the model reports as fully done advance their baseline, so an unfinished repo is retried on the next run.
- **Running it headless safely:** deny rules on the live vault and the repos, no commit or push for the model, and a hard timeout.
- **What gets evaluated:** the model's page edits, which a human labels Pass/Fail.

# A sync hook that failed silently for two weeks

## What happened

A hook commits after every note write, then runs `git pull --rebase` and pushes. One day the scheduled job and a live session changed the same notes. The rebase conflicted.

## How it showed up

It didn't. Sessions carried on as normal. About two weeks later I ran `git status -sb` and saw that my branch was about 93 commits ahead and 10 behind.

Every write since the conflict had been committed locally and had failed to push. The daily job kept working from the remote copy, which was now stale.

## Root cause

The hook did the careful thing: it aborted the rebase, kept the local commit and exited with an error. But its message went to stderr with exit code 1, and that never appeared in my sessions. Each later write hit the same conflict again.

## Fix

I merged once and resolved the two conflicting files by hand.

The rest is what I should add, and have not confirmed as done:

- Make the failure loud. In a `PostToolUse` hook, exit code 2 sends stderr back to Claude, so the session sees it.
- Check ahead and behind counts on a regular basis, for example at session start.

```bash
if ! git pull -q --rebase origin main; then
  git rebase --abort
  echo "Notes sync FAILED. Commits are local only. Tell the user." >&2
  exit 2
fi
git rev-list --left-right --count origin/main...HEAD   # behind, ahead
```

## Takeaway

Failing safely is not enough. If nobody hears the failure, it keeps failing. Check that your error messages reach someone.

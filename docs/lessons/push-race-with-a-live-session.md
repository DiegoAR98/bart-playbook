# A push race between a scheduled job and a live session

## What happened

A scheduled job and a live Claude Code session both wrote to the same notes repo, on the same branch, at about the same time.

## How it showed up

The job's push was rejected on one of its first real runs. The remote had a commit that the job had not seen.

## Root cause

The job fetched, did its checks and committed. The live session pushed in that window. A push is only accepted if it builds on the current remote tip.

## Fix

Nothing was lost. The job works in its own git worktree, and the commit was still there. I re-ran the finish step, which checks the commit again, rebases it and pushes it. It does not make a second commit.

A small retry would handle this without me. I have noted it as an option:

```bash
for attempt in 1 2 3; do
  git pull --rebase origin main || { git rebase --abort; exit 1; }
  git push origin HEAD:main && exit 0
done
exit 1
```

A conflict still stops it. The live edit wins, and it never force-pushes.

## Takeaway

If two writers share a branch, a rejected push will happen. Make the last step safe to run again, and keep the work until the push succeeds.

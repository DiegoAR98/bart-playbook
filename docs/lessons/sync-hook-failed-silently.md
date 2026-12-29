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

Then I made the failure loud. On a failed rebase or push, the hook now prints JSON to stdout and exits 0. `systemMessage` shows a warning in the session, and `additionalContext` passes the last lines of git output to Claude with "Tell the user."

```bash
if ! git pull -q --rebase origin main >"$log" 2>&1; then
  git rebase --abort
  python3 -c '
import json, sys
msg = "Notes sync FAILED. Commits are local only, not on the remote."
print(json.dumps({"systemMessage": msg, "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": msg + " Tell the user. Git output:\n" + sys.argv[1]}}))
' "$(tail -n 8 "$log")"
  exit 0
fi
```

I tested it on a scratch repo with a forced conflict: the warning appeared, and the success path stayed quiet.

It also helps to check ahead and behind counts now and then, for example at session start:

```bash
git rev-list --left-right --count origin/main...HEAD   # behind, ahead
```

## Takeaway

Failing safely is not enough. If nobody hears the failure, it keeps failing. Check that your error messages reach someone.

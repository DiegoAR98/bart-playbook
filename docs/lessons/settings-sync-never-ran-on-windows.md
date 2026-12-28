# A settings sync that never ran on Windows

## What happened

A hook mirrors my Claude Code config into a repo, so my machines share it. It copied the settings file with a short inline Python script.

## How it showed up

The settings file never synced from my Windows machine. Nothing reported an error.

## Root cause

In Git Bash, `$HOME` looks like `/c/Users/...`. Git Bash converts such paths for Windows programs in arguments, but not inside code. Windows Python could not find the file, and `2>/dev/null` hid the error.

```bash
# broken: the path is inside the code
python3 -c "open('$HOME/.claude/settings.json')" 2>/dev/null
```

## Fix

Pass paths as arguments.

```bash
python3 -c 'import sys; open(sys.argv[1], encoding="utf-8")' \
  "$HOME/.claude/settings.json"
```

The same repo had also got stuck because two machines changed the same mirrored file. The repo is a one-way mirror of each machine's files, so this machine's copy should win:

```bash
git pull --rebase -X theirs origin main
```

In a rebase, "theirs" is the commit being replayed, which is your own. Only use this where overwriting the other side is what you want.

## Takeaway

On Git Bash, keep paths out of inline code. And don't send errors to `/dev/null` in a job nobody watches.

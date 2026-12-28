# Git Bash rewrote `origin/main:path`

## What happened

During a headless run on Windows, the model tried to read a file from a remote branch with `git show origin/main:<path>`.

## How it showed up

Git failed with an "unknown revision or path" error. The command was correct.

## Root cause

Git Bash converts arguments that look like Unix paths before it hands them to a Windows program. An argument with a colon can look like a list of paths. So it was rewritten:

```text
typed:     origin/main:.gitignore
received:  origin\main;.gitignore
```

## Fix

The wrapper script exports `MSYS2_ARG_CONV_EXCL`. It is a `;`-separated list of argument prefixes that Git Bash must leave alone. The model's shell inherits it.

```bash
export MSYS2_ARG_CONV_EXCL='origin/;HEAD:;HEAD~;HEAD^'
git show origin/main:.gitignore
```

I tested it from inside the headless run's shell, not only from my own.

## Takeaway

When a correct command fails on Windows, check what the program actually received. Put the setting in the script, so every run gets it.

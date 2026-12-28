# `--push` never shifted its argument

## What happened

The script behind my scheduled job takes a `--push` flag. Without it, a run is a dry run.

## How it showed up

`finish --push` looped forever. I found it during a supervised run, before the first scheduled one. Every scheduled run would have hung until its time limit.

## Root cause

The option loop set the flag but did not `shift`. `$1` stayed `--push`, so the loop matched it forever.

```bash
while [ $# -gt 0 ]; do
  case "$1" in
    --push) PUSH=1 ;;         # bug: nothing removes $1
    *) echo "unknown: $1" >&2; exit 1 ;;
  esac
done
```

## Fix

```bash
    --push) PUSH=1; shift ;;
```

Dry runs never pass the flag, so the earlier plumbing tests did not reach this line.

## Takeaway

Test the exact command the scheduler will run, with all its flags. A dry run skips the branches that matter most. Do one supervised run before you let it run alone.

# The scan skipped every grouped repo

## What happened

A scanner looks for new commits in all my repos. Some top-level folders are not repos. They are groups that hold several repos.

## How it showed up

Whole groups never appeared in my notes. One of the skipped repos had about 970 commits in 45 days.

## Root cause

The scanner looked only at top-level folders and had a hardcoded skip list of group folders. A comment said "look one level down". The code just skipped them. A new group would have been missed too.

## Fix

Any top-level folder without `.git` is now scanned one level down. Repos are keyed by relative path, such as `Group/service-api`. A second clone of the same origin URL is skipped.

```python
for child in sorted(root.iterdir()):
    if not child.is_dir():
        continue
    if (child / ".git").exists():
        found.append(child)
    else:
        found += [sub for sub in sorted(child.iterdir())
                  if (sub / ".git").exists()]
```

A dry run now lists what it found and what it skipped.

## Takeaway

A comment that describes what code should do is not a test. A dry run that prints what it found would have caught this on day one.

# An auto-commit hook pushed more than the page

## What happened

A hook commits and pushes my notes repo after every note write. One day a whole folder had been dropped into the repo.

## How it showed up

The next note write pushed the entire folder to the remote, along with the one page I meant to save.

## Root cause

The hook runs `git add -A`. That stages everything in the working tree, not the file that triggered the hook. Anything lying around goes out with the next write.

## Fix

The safer design is to stage only the file that was written, and to keep drop-in material outside the repo or in `.gitignore`.

```bash
# the path comes from the hook's input
git add -- "$written_file"
git commit -q -m "auto: note update"
```

This has a cost: files changed by other routes are no longer picked up, so they need their own commit.

I have not made that change yet. My hook still uses `git add -A`, so I treat the repo folder as "anything here gets published".

## Takeaway

An automatic push has no review step, so make its scope as narrow as you can. Stage by path.

# Windows Python read git output as cp1252

## What happened

A script reads commit messages from many repos by calling git from Python. It started to include more repos.

## How it showed up

The scan crashed with two errors:

```text
UnicodeDecodeError: 'charmap' codec can't decode byte 0x9d ...
AttributeError: 'NoneType' object has no attribute 'splitlines'
```

The scheduled run would have hit the same crash.

## Root cause

On Windows, `subprocess.run(..., text=True)` decodes with the locale code page, here cp1252. Git writes UTF-8. One commit message had a byte that cp1252 cannot decode. A closing curly quote is an example: its UTF-8 form ends in `0x9d`.

The second error followed from the first. Decoding failed, so the captured output was `None`.

## Fix

Say which encoding to use.

```python
result = subprocess.run(
    ["git", "log", "--format=%s"],
    capture_output=True, text=True,
    encoding="utf-8", errors="replace",
)
```

`errors="replace"` means one odd byte costs one character, not the whole run.

## Takeaway

On Windows, never rely on the default encoding. Set it on every subprocess call and file read.

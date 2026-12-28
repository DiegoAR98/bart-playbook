# A state file was silently reset

## What happened

A scheduled job keeps a state file that records the last commit it has read in each repo. The file is Markdown, so I can read it in my notes, with the data in a JSON code block.

## How it showed up

The step that gathers new commits crashed on the file. The step that finishes a run did something worse: it wrote a fresh state without complaint.

## Root cause

Both steps expected bare JSON. The parse failed, and the finish step treated that as "no state yet" and started from empty.

## Fix

Both steps now read the JSON from inside the code block.

```python
import json, re
from pathlib import Path

def load_state(path: Path) -> dict:
    if not path.is_file():
        return {}                      # first run: fine
    text = path.read_text(encoding="utf-8")
    block = re.search(r"```[a-z]*\n(.*?)\n```", text, re.S)
    return json.loads(block.group(1) if block else text)  # bad data: raise
```

## Takeaway

A missing file and an unreadable file are different things. Start fresh only for the first. For the second, stop and say so.

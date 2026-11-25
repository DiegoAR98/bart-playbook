# A notes vault as Claude's memory

> Status: outline.

## Outline

- **Why a vault instead of the built-in memory.** It's versioned, you can read and edit it, the same store serves every agent, and it is plain Markdown.
- **Layout:** one entity per file, Title Case names, and folders for projects, people, notes and agent files.
- **Recall protocol:** orient, search, then read the matching pages before acting.
- **Capture protocol:**
  - a dated `## Log` per page
  - promote durable facts into sections
  - wikilinks between pages
  - search before creating a page
- **Living reference vs history:** a project's `features/` pages are current understanding, kept up to date. Its record of completed work is history and is not rewritten.
- **Sync:** an auto-commit hook pushes the vault after every write.
  - Its sharp edge: it sweeps in everything in the folder, not just the page you wrote. See [lessons](lessons/).
- **Access:** an MCP server for the notes app, or direct file edits.

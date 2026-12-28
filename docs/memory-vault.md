# A notes vault as Claude's memory

How I give Claude Code a memory that outlives the session: a folder of Markdown notes that it reads before acting and writes to as it works.

The paste-ready version of these rules is in [`claude-md/memory-vault.md`](../claude-md/memory-vault.md).

## The idea

A long conversation that leaves no file behind has left nothing behind. Repos hold the code. The vault holds what surrounds it: decisions, progress, open loops, gotchas and who is who.

I use it instead of Claude Code's built-in memory because:

- it is plain Markdown, so I can read, search and fix it myself
- it is in git, so every change has a history and can be undone
- any agent that can read files can share the same store

## Layout

```
vault/
├── Welcome.md          entry point, links to everything
├── TODO.md             open items worth tracking across projects
├── people/             one page per person
├── projects/
│   └── <Area>/
│       ├── <Project>.md             main page
│       └── <Project>/
│           ├── features/            current understanding
│           └── work implemented/    record of finished work
├── notes/              anything not tied to one project or person
└── agent/
    └── AGENTS.md       the conventions Claude follows
```

One entity per file. The file name is the entity's name in Title Case (`Billing API.md`, `Jane Doe.md`). Names are unique across the vault, so a bare `[[Billing API]]` link always resolves. Full conventions live in `AGENTS.md`, so `CLAUDE.md` can stay short.

## Recall

At the start of any task that touches a person, project, system or earlier decision:

1. Orient on `Welcome.md`.
2. Search for the entities involved, by text or by frontmatter.
3. Read the matching pages **before** acting.

If there is no page yet, carry on and capture what you learn.

## Capture

When something durable turns up, update the page it belongs to. Search before creating one. Append to a dated `## Log`, promote lasting facts into topic sections, and link related pages with `[[wikilinks]]`.

A made-up example:

```markdown
---
feature: Invoice Export
project: Billing API
status: active
---

# Invoice Export

Builds the monthly invoice file for [[Jane Doe]]'s finance team.

## Current understanding
- Runs as a scheduled job, not on request.
- Totals are rounded per line, then summed.

## Log
- 2026-03-02: Totals differed by one cent. Cause: rounding order.
- 2026-03-09: Jane confirmed per-line rounding is what finance expects.
```

Keep edits surgical, and write only what has real backing. A thin page is better than a padded one.

## Living reference vs history

The two subfolders do different jobs.

| Folder | Holds | How it changes |
|---|---|---|
| `features/` | How a feature works today | Re-read and corrected each time the feature comes up |
| `work implemented/` | What was delivered, and when | Written once, then left alone |

When I ask Claude to "get context" on a feature, it reads the code, the git history and the existing pages, then creates or updates the `features/` page.

A scheduled job also folds each day's work into the vault. See [dreaming](dreaming.md).

## Access

Claude reaches the vault through an MCP server for the notes app, or by editing the files directly. MCP gives it the app's search and structured queries. Direct edits work with no app running.

## Sync

The vault is a git repo. A `PostToolUse` hook runs after writes: it commits locally, rebases onto the remote, then pushes. Claude never runs git for memory. The hook matches the Write and Edit tools (for paths inside the vault) and the notes MCP tools.

## Sharp edges

I learned these by using it.

**It commits more than the page you wrote.** The hook runs `git add -A`, so anything else sitting in the folder goes to the remote too: a dropped-in export, a scratch file, someone's secret. In a code repo I never do this. In a vault I accept it so that no memory is left uncommitted, which means nothing belongs in that folder that I would not push. And because the matcher covers every notes tool, even a read can trigger the sweep.

**It can fail silently for weeks.** Say the scheduled job pushed first and the rebase conflicts. The commit is safe on my machine but not on the remote. The hook writes an error, but a session does not show it, and a hook command ending in `2>/dev/null || true` throws away both the message and the exit code.

- Make failures loud. Drop that suffix, and have the hook print `{"systemMessage": "Vault push failed: ..."}` to stdout and exit 0, so the warning appears in the session.
- Now and then, run `git fetch`, then `git status -sb`, and look for "ahead" or "behind".

**Shell edits do not trigger it.** A hook on the Edit and Write tools does not fire when a bash command changes a file. That change waits, uncommitted, until the next tool write sweeps it up. Write memory with the tools.

Failure stories like these are collected in [lessons](lessons/).

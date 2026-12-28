# Guardrails: from CLAUDE.md prose to hooks

An instruction in CLAUDE.md is a request. The model usually follows it, and "usually" is not enough for some rules. The paste-ready section is in [`claude-md/guardrails.md`](../claude-md/guardrails.md).

## The principle

**If code can check a rule, enforce it with code.** Use a hook or a permission rule. Keep prose for judgment calls, such as when to ask or how much to change.

Keep a short line in CLAUDE.md as well, so the model knows why it was blocked and what to do next.

## A network guard

Some databases only exist on a private network. When I am not connected, a query fails on name resolution, which looks like a broken query or a bad password. The model may then start "fixing" things that were never broken.

A `PreToolUse` hook catches this before the command runs: if the command names a private host and the host does not resolve, block it.

```python
import json, re, socket, sys

cmd = json.load(sys.stdin).get("tool_input", {}).get("command", "")
if re.fullmatch(r"(nslookup|ping) +[\w.-]+", cmd.strip()):
    sys.exit(0)  # let a lone manual check through

for host in re.findall(r"[\w-]+(?:\.[\w-]+)*\.corp\.example", cmd):
    try:
        socket.getaddrinfo(host, None)
    except OSError:
        print(f"NETWORK-GUARD: {host} does not resolve. Stop and ask me to "
              "connect. Do not retry or look for another route.", file=sys.stderr)
        sys.exit(2)
```

Register it in `settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash|PowerShell",
        "hooks": [
          {
            "type": "command",
            "command": "f=\"$HOME/.claude/hooks/network-guard.py\"; [ -f \"$f\" ] || exit 0; python3 \"$f\""
          }
        ]
      }
    ]
  }
}
```

**Exit codes matter.** Exit 2 blocks the call, and whatever the hook wrote to stderr goes to the model. Other error codes do not block, so a guard that crashes lets the command through.

**Write the message for the model.** Say what is wrong, what to do ("stop and ask me to connect") and what not to do. A bare "denied" invites a workaround.

## Permission deny rules

Some rules need no script. A deny rule in `settings.json` covers folders Claude must never write to, and commands it must never run:

```json
{
  "permissions": {
    "deny": [
      "Edit(~/.claude/projects/**/memory/**)",
      "Bash(git push --force:*)",
      "Bash(git push -f:*)"
    ]
  }
}
```

I use the first one because my memory lives in a notes vault ([memory vault](memory-vault.md)), not in the built-in folder.

Know what a pattern does not cover. A `Bash(...)` rule matches the start of a command, so a force flag placed later slips past. An `Edit(...)` rule does not stop a script that writes the file itself. Protect what really matters on the server too, for example with branch protection.

## A secret scan before anything leaves

This repo will be public, so [`scripts/publish-check.py`](../scripts/publish-check.py) runs as git hooks on commit, commit message and push. Git does not install hooks on clone, so run `bash scripts/install-hooks.sh` once per clone. The check:

- scans file contents, file names and commit messages for common secret patterns and a list of banned terms
- requires GitHub noreply commit emails
- blocks file types a text scan cannot read, unless they are on an allow list

The banned-term list lives **outside the repo**, because a list of private names is itself private. If the list is missing or empty, the check **fails closed**: nothing gets through.

One limit: at push time it scans the files at `HEAD`, not every intermediate commit, so the commit-time hook matters.

## Make hooks portable

I sync settings between machines, and a hook's script may not be on all of them. Python exits with code 2 when it cannot open a script, which is the same code as "block". Without a check, a machine that lacks the script blocks every matching command.

So test for the file first, as in the registration above: `[ -f "$f" ] || exit 0`.

The cost is that on that machine the guard is silently off. That is acceptable for the network guard, which saves me confusion. It is not acceptable for the publish check, which is why that one fails closed.

## What hooks cannot see

The network guard reads the command line. It does not see a host that a script reads from `.env` or a config file. The manual rule still applies there: resolve the host before the first query.

## Windows and Git Bash gotchas

**Path conversion stops at inline code.** Git Bash converts `/c/...` paths to Windows paths in command arguments and environment variables, but not inside code you pass as a string.

```bash
python -c "open('/c/data/config.json')"                             # file not found
python -c "import sys; open(sys.argv[1])" /c/data/config.json       # works
```

Pass paths as arguments.

**A hook's errors may be invisible.** The mistake above silently broke my config sync for weeks, until I passed the paths as arguments. Python did raise an error, but I never saw it, because the hook's stderr was hidden. A `2>/dev/null || true` at the end of a hook command guarantees that.

Make failures surface: write them to a log you read, or have the hook report them. After adding a hook, break it on purpose once and check that you notice.

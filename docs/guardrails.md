# Guardrails: from CLAUDE.md prose to hooks

> Status: outline.

## Outline

- **Principle:** if a rule can be checked by code, enforce it with a hook or a permission rule. Prose is for judgement calls.
- **Examples:**
  - **Network guard:** a PreToolUse hook that blocks commands naming a private host when that host doesn't resolve. It catches "the VPN is off" before a confusing timeout.
  - **Permission deny rules** for folders Claude must never write to.
  - **Secret scans** before anything is pushed.
- **Make hooks portable:** check that the script exists before running it. Otherwise a synced settings file blocks every command on a machine that lacks the script.
- **Exit codes and messages:** exit 2 blocks the call. Make the message tell the model what to do next.
- **Limits:** a hook only sees the command line, not values a script reads from `.env`.

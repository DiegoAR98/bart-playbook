# Guardrails

Some rules are enforced by hooks, not just by this file. When a hook blocks a call, its message says why. Read it and follow it; don't retry the same call, and don't look for another way around the block.

Example, for a private network that must be connected before reaching internal databases:

> Before reaching any `<internal domain>` host, the host must resolve to a private address. A PreToolUse hook blocks commands that name such a host while it doesn't resolve, with a `NETWORK-GUARD` message. On that message, stop and ask me to connect. The hook can't see hosts that scripts read from `.env`, so check by hand in that case (`nslookup <host>`).

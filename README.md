# dreamcode

How I work with Claude Code day to day: the loop I follow, the rules I give it, the
hooks that enforce those rules, and the lessons I learned when things broke. Take
what is useful and adapt it.

The name comes from **dreaming**, the scheduled job at the center of it. Claude works
with me during the day; then a headless run reads the day's commits and folds what
it learned into a notes vault, the way sleep consolidates memory. The next session
starts from what the vault knows, not from a blank context.

> Status: being consolidated. The repo is private until the first version is ready.

## The loop in one paragraph

Every task starts by recalling what I already know from a notes vault that serves as
Claude's long-term memory. Planning runs on a fast model at low effort, implementation
on a mid-size model, and review on the strongest model at high effort. Anything durable
I learn goes back into the vault as I work, and a scheduled job folds each day's work
into it behind scripted checks. Rules that can be checked by code become hooks instead
of prose. Anything driven by a model gets evaluated the way Hamel Husain teaches: look
at real outputs first, then write binary pass/fail checks.

## What's here

| Folder | What it holds |
|---|---|
| [`docs/`](docs/) | The workflow, written up: [workflow](docs/workflow.md), [memory vault](docs/memory-vault.md), [dreaming](docs/dreaming.md), [evals](docs/evals.md), [guardrails](docs/guardrails.md), [building a game](docs/game-dev.md), [first-person animations](docs/game-animation.md) |
| [`docs/lessons/`](docs/lessons/) | Ten short write-ups of real failures and what fixed them |
| [`claude-md/`](claude-md/) | CLAUDE.md sections you can paste into your own and adapt |
| `scripts/` | Repo tooling (the publish check below) |

Planned: an installable Claude Code plugin with the generic skills and hooks.

## How this repo stays clean

Everything here is written for a general audience. Before every commit and push,
`scripts/publish-check.py` scans file contents, file names, commit messages and author
emails against a private list of banned terms that is kept outside the repo, plus
common secret patterns. It fails closed if that list is missing. To use the same setup
in a fork: create your own list at `~/.claude/playbook-denylist.txt` and run
`bash scripts/install-hooks.sh`.

## License

MIT. See [LICENSE](LICENSE).

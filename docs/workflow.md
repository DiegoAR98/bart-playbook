# Workflow

How I work on a task with Claude Code: what happens before the first edit, which model does what, and what "done" means.

The paste-ready model rules are in [`claude-md/model-selection.md`](../claude-md/model-selection.md). The memory rules are in [`claude-md/memory-vault.md`](../claude-md/memory-vault.md).

## The idea

A model starts every session knowing nothing about my work, and it is quick to guess. So each task starts with reading what I already know, makes its assumptions visible, and ends with evidence.

## The loop

1. Recall what the vault says.
2. State the assumptions, the plan and the check that will prove it worked.
3. Implement the smallest change.
4. Run the check. Review the diff.
5. Write down anything durable.

For a trivial task, use judgement and skip the ceremony.

## Recall first

Before touching a project, a person or a past decision, Claude searches the [memory vault](memory-vault.md) and reads the matching pages. This is where an earlier gotcha or a settled decision comes back. If there is no page yet, it carries on and captures what it learns.

## Three phases, three model settings

| Phase | Model | Effort |
|---|---|---|
| Discovery, planning, research, design decisions | Fast model | Low |
| Implementation, writing and editing code | Mid-size model | Medium |
| Code review, checking finished work, verification | Strongest model | High |

**Why split.** It puts the most expensive thinking where a mistake would otherwise ship: the review. Implementation against a clear plan does not need it. A reviewer on a different model, with fresh context, is also less likely to share the author's blind spots.

**When to break it.** It is a default, not a law.

- A trivial change does not need three phases.
- A hard bug or a costly design choice may deserve the strongest model from the start.
- If the implementer keeps failing the same step, move up a tier instead of retrying.

## Think before coding

These rules build on the [Karpathy-inspired guidelines](https://github.com/forrestchang/andrej-karpathy-skills) by forrestchang, drawn from Andrej Karpathy's observations on how models go wrong when coding.

- State assumptions. If unsure, ask.
- If a request can be read two ways, show both. Do not pick silently.
- If there is a simpler approach, say so.
- Write the minimum code that solves the problem. Nothing speculative.
- Touch only what the task needs. Every changed line traces to the request.
- Mention unrelated dead code. Do not delete it.

## Define done as something checkable

"Make it work" forces constant back and forth. A check lets Claude loop on its own.

| Vague | Checkable |
|---|---|
| Add validation | Tests for invalid input fail, then pass |
| Fix the bug | A test reproduces it, then passes |
| Refactor this | The suite passes before and after |
| Make it faster | A measured number, before and after |

A report says what was run and what came out. If something was not run, it says so.

## Capture as you go

Write to the vault when something durable appears: a decision and its reason, progress, a closed loop, a gotcha, or feedback on how I want things done. Do it then, not at the end. Long sessions get summarised or cut off, and whatever is not in a file is gone.

## Subagents

Delegate when the parts are independent, when answering means reading across many files and only the conclusion matters, or when I want a review that is not anchored on the author's opinion. A few tool calls are faster to do directly.

A subagent knows only what the brief says. A good brief has:

- the goal, and why
- what is already known or ruled out
- the files worth reading
- the scope, including what not to touch
- what to report back, including what it was unsure about

Its report is a claim, not proof. Check what matters.

## AI as a force multiplier

The model amplifies what I understand about tradeoffs: time against space, cost against latency. It does not replace that understanding, and I need it to judge the output.

Three studies keep me honest:

- **Feeling faster is not being faster.** In a [METR randomized trial](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), 16 experienced developers working on their own mature repos took 19% longer with early-2025 AI tools, yet believed they had been about 20% faster. METR has since published a [follow-up](https://metr.org/blog/2026-02-24-uplift-update/) whose estimates lean towards a speedup with newer tools. The authors think the real effect is probably larger, but call the data weak, partly because many developers now decline to work without AI. So do not quote 19% as today's number. The gap between feeling and measurement is the part I keep.
- **Gains depend on experience.** [Three field experiments](https://www.microsoft.com/en-us/research/?p=1148213) at Microsoft, Accenture and a Fortune 100 company (Cui, Demirer et al.) found about 26% more tasks completed, with larger gains for less experienced developers.
- **Delegating can cost learning.** In an [Anthropic study](https://www.anthropic.com/research/AI-assistance-coding-skills) (Shen and Tamkin, January 2026), developers learning a new library with AI averaged 50% on a comprehension quiz against 67% without it, with the biggest gap on debugging. Those who asked conceptual "why" questions kept much more of their learning than those who had the AI write the code. The sample was small, especially within those groups.

What I do with this: somewhere unfamiliar, I ask "why" before I ask for code. And I measure before I claim a speedup.

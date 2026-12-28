# Evals for your own Claude setup

Skills, prompts, agents and CLAUDE.md are all software that a model runs, so they can get worse without anyone noticing. This page is how I check them.

The method is Hamel Husain's ([FAQ](https://hamel.dev/blog/posts/evals-faq/index.html), [course](https://ai.hamel.dev/eval-course), [skills](https://github.com/ai-evals-course/evals-skills)). The paste-ready rules are in [`claude-md/evals.md`](../claude-md/evals.md).

## The idea

Don't start with metrics. Start by reading what the model actually did. A score picked in advance measures what I guessed would go wrong, and the traces show what did.

## The loop

1. **Collect real traces.** Sessions, tool calls, agent conversations. Make up test data only when there is nothing real yet.
2. **Read about 30 of them myself.** For each one, write a plain note on the first thing that went wrong. I don't hand this reading to the model. It is where I learn what "good" means for my work.
3. **Group the notes** into failure modes and count them. Keep reading until new traces stop adding new modes.
4. **Fix the cheap things.** If an instruction was unclear or missing, rewrite it. Don't build a measurement for it.
5. **Write an evaluator only for failures that persist.** One per failure mode.

The model helps around this loop: it exports the traces, builds a labeling view and groups my notes. It does not invent the failure categories.

## Writing an evaluator

- **Binary pass or fail.** No 1–5 scales, no "helpfulness" score, no weighted total. A 3.4 out of 5 does not tell me what to fix.
- **Code first.** If the rule is objective, a script checks it. It is fast, free and gives the same answer every time.
- **A model judge only for what needs interpretation.** Before trusting it, compare it with my own labels and report two numbers: the true positive rate and the true negative rate. Plain accuracy hides a judge that passes everything when failures are rare.
- **Check which class is "positive".** Some material treats "a failure is present" as positive, and some tooling treats "pass" as positive. Don't mix numbers from the two.
- **Be suspicious of 100%.** It usually means the test is too easy or does not look where the failures are.

## Guardrails are not evals

| | Guardrail | Eval |
|---|---|---|
| When it runs | Before the action | After the fact |
| What it does | Blocks | Measures |
| Good for | Fast, certain rules | Anything that can wait, including judgment |

I never put a model judge inline. The blocking side is covered in [guardrails](guardrails.md).

## Where it shows up in my setup

- **A skill log.** One row per run of a skill I wrote: pass or fail, and for a fail, the first thing that went wrong. The log is new. The plan is to group the notes after 20 to 30 rows for one skill, then fix the skill.
- **A weekly session export.** A scheduled job writes the last seven days of sessions to a local folder, with a suggested sample of 30 to read.
- **Gates on the consolidation job.** The job that folds my work into the notes vault ([dreaming](dreaming.md)) must still be able to answer a fixed set of regression questions. If a fact disappears, the change is not committed. These are code checks, and the job cannot edit its own questions.

## Pitfalls

**A text match that looks right can be wrong.** A code check for "touched a database before checking the network" flagged 7 sessions. Checking them by hand showed most were harmless: checking whether a driver was installed, searching a config file, starting a local database in Docker. Check a proxy against hand labels before reporting any rate from it.

**Not every session is a session.** Two kinds distort rates unless you exclude or separate them:

- **Automated sub-sessions**, such as a review subprocess. Nobody typed them.
- **Continuations after compaction.** Their first message is a summary, not what I asked for.

**Session exports hold real credentials.** Commands carry passwords and tokens. Redact exports, keep them on your machine, and never put them in a notes repo or on GitHub.

## Process plugins and model upgrades

A process plugin makes the agent follow a fixed way of working. [Superpowers](https://github.com/obra/superpowers) is a well-known one: brainstorm, design, plan, write the test first, review.

[Randal Olson's benchmark](https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent) (December 2026, [data](https://github.com/rhiever/superpowers-benchmark)) ran 42 real issues through Codex CLI with three GPT-6.x models, with and without the plugin: 432 graded runs. I had Claude recompute the results from the raw `scores.csv` with a separate script, and the headline numbers matched.

| Model | Solved, without → with | 95% interval for the change, in points | Median time, with vs without |
|---|---|---|---|
| Strongest | 65.5% → 54.8% | −19 to −3 | 1.6× |
| Middle | 56.0% → 53.6% | −11 to +7 | 1.6× |
| Weakest | 27.4% → 34.5% | −5 to +20 | 3.5× |

The intervals come from resampling whole repositories.

**What holds up**

- **It was slower for every model**, in 65 to 72 of 72 paired runs.
- **It cost more** for the two stronger models: about 2.9× for the strongest (higher in 40 of 40 paired runs) and 2.6× for the middle one (37 of 40).
- **The strongest model solved fewer issues.** This one is real but thin: only 9 issues changed outcome, 8 for the worse and 1 for the better.

**What does not**

- The middle model's drop is noise.
- So is the weakest model's gain (sign test p = 0.58). The data does not show that the plugin suits smaller models.

**What was not tested:** Claude Code or Claude models, the plugin's step where it asks a person questions (patched out), vague tasks (every issue was fully specified), code quality, and plan mode.

### Outcomes, not compliance

The plugin does ship evals. They check whether the agent follows each skill. They do not check whether following it solves more tasks. A skill can pass every compliance test and still make the results worse.

So for anything I add to the agent, whether a plugin, a skill or a paragraph of instructions, the question is: **do the results get better with it than without it?**

And ask again when the model changes. Instructions that helped an older model can hurt a newer one.

I disabled the plugin for a trial on my own work, noting any session where its process would clearly have helped. That benchmark is not my stack or my model, so it is a reason to test, not a verdict.

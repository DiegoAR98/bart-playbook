# Evals (when building or changing anything model-driven)

Applies to MCP tools, agents, skills, prompts and this file. Method: Hamel Husain's evals course (skills: `npx skills add https://github.com/ai-evals-course/evals-skills`; start with `evals-start`).

- Look at real outputs before choosing metrics. Error analysis comes first: I write the notes on about 30 traces myself. You prepare the data and group my notes; never invent the failure categories.
- Binary pass/fail per failure mode. No 1–5 scales, no generic "quality" or "helpfulness" scores, no weighted composites.
- Use a code check (`write-code-eval`) whenever the rule is objective. Use an LLM judge (`write-judge-prompt`) only for what needs interpretation, and validate it against my labels (`validate-evaluator`, TPR/TNR) before trusting it.
- Fix an unclear prompt or instruction first. Write an eval only for failures that persist after the fix.
- Enforce objective rules with hooks or scripts, not prose.
- When I say a run of one of my skills passed or failed, append it to `<path to a skill eval log>`.

# Evals for your own Claude setup

> Status: outline. The method is Hamel Husain's ([FAQ](https://hamel.dev/blog/posts/evals-faq/index.html), [course](https://ai.hamel.dev/eval-course), [skills](https://github.com/ai-evals-course/evals-skills)). This page is about applying it to skills, prompts, agents and CLAUDE.md itself.

## Outline

- **Error analysis first.** Read about 30 real traces yourself, write a note on the first thing that went wrong in each, then group the notes into failure modes. Don't hand the reading to the model.
- **Binary pass/fail** per failure mode. No 1–5 scales and no composite scores.
- **Code checks before LLM judges.** Validate any judge against your own labels (TPR/TNR) before trusting it.
- **Fix unclear instructions before measuring anything.**
- **Guardrails vs evals:** inline hooks block in the moment, and evals run after the fact.
- **Where this shows up in practice:**
  - a pass/fail log for your own skills
  - a weekly session export to review
  - regression questions in the consolidation job
- **Pitfall:** a text-matching check that looks plausible can still be wrong. Check it against hand labels before reporting a rate from it.

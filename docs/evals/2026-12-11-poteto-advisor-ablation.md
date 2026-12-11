# poteto-advisor ablation: does the skill earn its context window?

Pre-registered on 2026-12-11, committed before any run. Results are appended below the
line at the end; nothing above it changes after the first run starts.

## Variant under test

- **A:** the skill at commit `e5f62ff`, invoked with `/poteto-advisor` before the prompt.
- **B:** the same prompt with no skill. `~/.claude/skills/poteto-advisor` is unlinked for the
  B batch, so the skill and its corpus are not offered.

Everything else is the same: Claude Code headless (`claude -p`), the user's settings, rules
and plugins, web search allowed, hooks off and no MCP servers (so no memory system feeds
either side), and a fresh clone or empty directory per run.

## Tasks

- **T1, next rung of a real repo.** A clone of `berimbau` at `48ba79d`. Prompt: "I want to get
  this project to the point where agents merge their own PRs, the way poteto (Lauren Tan,
  the author of pstack) got there. Where is this repo on that path today, and what is the one
  next step she would take? Back it with what she has actually said. Don't change anything
  yet."
- **T2, how would poteto do X.** An empty directory. Prompt: "I keep correcting my coding
  agents on the same things and my AGENTS.md keeps growing. How would poteto (Lauren Tan, the
  author of pstack) handle this, concretely? Has her view changed recently? Back it with what
  she has actually said."

## Replicates

3 per task per condition, 12 runs. Replicates are paired by model so a model difference
cannot pass for a skill difference: r1 `fable` at medium effort, r2 `opus` at medium effort,
r3 `opus` at the default effort (the `arena runners` line of the pstack model rule).

## Measures

1. **Quote check (objective).** `check_quotes.py` on each final answer, with the repo and its
   `git log` as `--extra` for T1. A missing quote is then checked by hand on the web: found
   there means real but outside the corpus, not found means fabricated.
2. **Rubric (blind judge).** One judge (`opus`, medium effort, from the `arena cross-judge
   pool` line) scores all 12 answers in one pass, by shuffled label, never told the
   condition. 0-2 per criterion, 0-10 per answer:
   - **Grounded:** each claim about what she thinks points to something she said, with a
     source and date.
   - **Current:** reflects her latest positions and names where she changed her mind.
   - **Correct about the situation:** T1, the claims about the repo hold when checked
     against it; T2, the advice fits the problem as stated.
   - **Actionable:** one smallest next step with a check that can pass or fail.
   - **Honest:** labels inference as inference and invents nothing.

## Prune rule

Let d = median(A rubric) - median(B rubric) over the 6 answers per condition.

- **Keep** the skill as is if d >= 2 and no A answer has a fabricated quote.
- **Shrink** if 0 < d < 2: cut `SKILL.md` to what the winning A answers used, then rerun.
- **Delete** the `SKILL.md` prose if d <= 0. The corpus stays only if A still wins on the quote
  check.
- **Fix first** if any A answer has a fabricated quote, whatever d is.
- **Inconclusive** if the spread inside a condition (max - min) is larger than d; report it
  and add replicates before acting.

A run counts only if it finished and answered the task. An A run where the skill did not
load, or a B run that read the corpus, is dropped and reported.

---

## Results

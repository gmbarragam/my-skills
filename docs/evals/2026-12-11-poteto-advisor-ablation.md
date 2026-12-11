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

Run on 2026-12-11. All 12 runs finished. Every A run loaded the skill and read the corpus;
no B run touched the skill or the my-skills repo (checked from each run's tool calls).

### Rubric (blind judge, opus medium, labels shuffled with seed 20261211)

| | T1 r1 / r2 / r3 | T2 r1 / r2 / r3 | median | cost |
|---|---|---|---|---|
| A, with the skill | 7 / 7 / 9 | 10 / 10 / 10 | 9.5 | $5.98 |
| B, without it | 4 / 5 / 5 | 9 / 8 / 8 | 6.5 | $5.05 |

d = 3. A beat B in all 6 model-paired comparisons (sign test p = 1/64).

### Quotes

| | quotes in the corpus | real, outside the corpus | fabricated |
|---|---|---|---|
| A | 69 | 4 pstack, 2 transcript with filler words removed | 2, both in A-T2-r1 (fable) |
| B | 22 | 25 pstack, 19 pages the run fetched | 1, in B-T2-r1 (fable) |

Missing quotes were split by `classify.py` (in pstack, or in a tool result the run received)
and the rest by hand. A's other 3 missing quotes are its own text, not attributed to her.
The two fabrications have one shape: her "change of mind" summarized inside quote marks.
The judge missed A's and scored that answer 2 on Honest; the script caught it.

### Decision under the pre-registered rule

- **Keep** fires: d = 3 >= 2.
- **Fix first** fires: A-T2-r1 has fabricated quotes.
- **Inconclusive** fires as written: B's spread (4 to 9) exceeds d. That spread is the gap
  between the two tasks, not noise: within a task the widest spread is 2 and the A-B gap is
  2 to 5. The rule should have been per task. It is reported here, not rewritten.

### Where the gap comes from

- **T1:** the skill's step 3 sends the agent to measure each rung, so every A run ran the
  gate and found that CI had been billing-blocked since 07:30 and that 7 PRs merged red.
  No B run found both. The gap is the procedure, not the corpus.
- **T2:** the corpus gives the December shift ("unstructured text is a liability", run
  evals) with dates. One B run found it on the web (9); the other two missed it (8).
- **Against A:** the judge flagged A answers that present the 7-rung ladder as her words.
  It is the skill's synthesis.
- **For discovery:** B runs found her post "my agents now merge their own PRs. i do code
  review now by looking at what they landed on main when i was away or asleep", which is
  on T1's exact topic and is not in the corpus.

### Limits

3 replicates per cell, one judge, and the judge is Claude like every candidate (no other
vendor is available here). The judge read the local corpus to check quotes, so it could
tell A answers by the ladder; it used that against them.

### Fix and its check

`SKILL.md` now says the ladder is the skill's reading, and makes `scripts/check_quotes.py`
a step before replying. Rerun of T2 on fable, 3 replicates: every run called the checker
(6 to 10 times), 0 fabricated quotes (58 in the corpus, 2 real pstack quotes), cost about
$1.10 a run against $0.88 before.

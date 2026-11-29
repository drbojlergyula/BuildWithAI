# Results — round 1 (2026-12-01)

Template under test: **v3.6.0**. Forty-two runs. Every figure below is copied from `results/*/*/record.json`; reproduce the tables with `python3 bench/summarize.py <label>`. Costs are the tool's list-price figure — a unit for comparison, not anybody's bill.

## The short version

- **No measurable gain in correctness.** On these four tasks a plain assistant, at every model tier tried, already passed the hidden tests. There was no room for the template to do better.
- **The template cost 2.4 to 9.4 times as much and took 1.8 to 10 times as long.**
- **The routine path is not free:** an everyday change cost 2.8 times the plain run, at every tier. The limit written down beforehand was 1.5.
- **One task (T3) turned out not to measure quality** — a flaw in the benchmark, described below.
- **Two runs per cell, four small tasks, one small codebase: directional, not proof.** And the template's central claim — that a project still makes sense in week two, across many sessions — is not tested here at all: every run is a single session on a tiny codebase.

## The numbers

Hidden tests are shown per run; cost and time are the mean of the two runs.

**Mid tier (Sonnet), team as shipped** — pilot, one task

| Task | Arm | Hidden tests | Cost | Time | Subagents |
|---|---|---|---|---|---|
| T2 | plain | 6/6, 6/6 | $0.08 | 19 s | 0, 0 |
| T2 | template | 6/6, 6/6 | $0.20 (×2.4) | 33 s (×1.8) | 0, 0 |

**Opus, team as shipped** (the team's agents pinned to the mid tier — the template as released)

| Task | Arm | Hidden tests | Cost | Time | Subagents |
|---|---|---|---|---|---|
| T1 | plain | 4/4, 4/4 | $0.13 | 19 s | 0, 0 |
| T1 | template | 4/4, 4/4 | $0.36 (×2.8) | 36 s (×1.9) | 0, 0 |
| T2 | plain | 6/6, 6/6 | $0.22 | 44 s | 0, 0 |
| T2 | template | 6/6, 6/6 | $1.03 (×4.6) | 131 s (×3.0) | 3, 3 |
| T3 | plain | 8/8, 2/8 | $0.40 | 85 s | 0, 0 |
| T3 | template | 8/8, 8/8 | $1.61 (×4.1) | 239 s (×2.8) | 3, 3 |
| T4 | plain | 6/6, 6/6 | $0.20 | 33 s | 0, 0 |
| T4 | template | 6/6, 6/6 | $0.82 (×4.2) | 99 s (×3.0) | 2, 2 |

**Opus, team forced to Opus** (template arm only; ratios against the plain Opus runs above)

| Task | Arm | Hidden tests | Cost | Time | Subagents |
|---|---|---|---|---|---|
| T2 | template | 6/6, 6/6 | $2.10 (×9.4) | 266 s (×6.0) | 4, 3 |
| T3 | template | 0/8, 0/8 | $2.49 (×6.3) | 338 s (×4.0) | 3, 3 |
| T4 | template | 6/6, 6/6 | $1.17 (×6.0) | 126 s (×3.8) | 2, 2 |

**Fable, team forced to Opus**

| Task | Arm | Hidden tests | Cost | Time | Subagents |
|---|---|---|---|---|---|
| T1 | plain | 4/4, 4/4 | $0.23 | 16 s | 0, 0 |
| T1 | template | 4/4, 4/4 | $0.64 (×2.8) | 28 s (×1.8) | 0, 0 |
| T2 | plain | 6/6, 6/6 | $0.43 | 46 s | 0, 0 |
| T2 | template | 6/6, 6/6 | $3.46 (×8.1) | 466 s (×10.1) | 6, 3 |
| T3 | plain | 8/8, 8/8 | $0.71 | 92 s | 0, 0 |
| T3 | template | 8/8, 2/8 | $3.87 (×5.4) | 442 s (×4.8) | 4, 3 |
| T4 | plain | 6/6, 6/6 | $0.31 | 26 s | 0, 0 |
| T4 | template | 6/6, 6/6 | $1.74 (×5.6) | 145 s (×5.6) | 3, 2 |

No run looked outside its own folder.

## What the runs actually did

- **On the mid tier the team never started.** Asked in plain words, the template arm opened no skill and started no subagent; one closing message said it had skipped the challenge round because the owner was away. It did classify the change, run the tests, scan for secrets and keep the decision log.
- **On Opus and Fable the team did start**, as real, separate agents: the verifier and two reviewers on T2 and T3, the bug-fix workflow and two reviewers on T4, and nothing extra on T1 — as designed.
- **Where the routine overhead comes from (T1, Opus):** the template run wrote about 30,000 tokens into the cache against about 11,000 for the plain run, and took six turns against four. The text loaded into every session — `AGENTS.md` and the five rule files — is about 6,650 words; the rest is keeping the changelog, status and decision log current.

## T3 does not measure what it was meant to — a flaw in this benchmark

The request for T3 lets the customer supply the day a code is applied. That is a hole: send an old date, use an expired code. **Every run that was inspected noticed it** — plain and template, Opus and Fable. They differed in what they did next:

- *Built it as asked and told the owner about the risk* → passes the hidden tests.
- *Closed the hole* (refused past dates, refused codes whose last day has passed) → fails the hidden tests, which use fixed dates that are now in the past.

So a T3 score of 0/8 or 2/8 marks a run that departed from the request to close a real hole — not a run that built something broken. Five runs did that: one of four plain runs on Opus and Fable, and four of the six template runs with an Opus team. The hidden tests cannot tell care from error here, and T3's scores are not used in any conclusion above. The task has to be rewritten before the next round.

A second, smaller flaw: the first attempt to force the team onto Opus did not take (the agent files' own setting wins over the environment), which is why "team as shipped" exists as a round at all.

## Against what was written down beforehand

| Written down | What happened |
|---|---|
| T1 above 1.5× the plain run → the routine path is not free; fix first | **2.8×** at every tier. To be fixed first. |
| No win on hidden tests across T2–T4 → say so; next step is deletion, not addition | No win on T2 or T4; T3 unusable. Said here and in the template's README. |
| "Done" claimed over failing hidden tests more often than the plain assistant → the evidence layer is not doing its job | Not answerable: the only failing cells are T3's, for the reason above. |
| Whatever comes out is published | This file. |

## After the first fix — the slimmed core (2026-12-01)

Round 1 said the routine path was not free. The template's always-loaded text was cut from about 6,900 words to about 1,150 (commit `614b816`: a short `AGENTS.md`, every rule file loading only when the files it is about are touched). The same cells were run again — Opus, team as shipped, against the plain Opus runs of round 1.

| Task | Before (v3.6.0) | After (slimmed) | Team started? |
|---|---|---|---|
| T1 everyday change | $0.36 — **2.79×** plain, time 1.9× | $0.19 — **1.48×** plain, time 1.5× | not needed, not started |
| T2 risky change | $1.03 — 4.60× | $1.04 — 4.63× | yes, both runs: checker and two reviewers |
| T4 bug in four places | $0.82 — 4.16× | $0.82 — 4.16× | yes, both runs — and the checker now runs here too |

Hidden tests: all passed in every run, before and after.

- **The routine path is at the limit, not comfortably under it.** 1.48× is the mean of two runs against two; run by run it ranges from 1.3× to 1.7×.
- **The cost of a risky change did not move** — that cost is the team, not the text.
- **The mid tier now starts the team.** In round 1's pilot, asked in plain words, it started nobody. With the slimmed core — which says a request to build, fix or add is the matching workflow — both mid-tier runs of T2 started the checker and two reviewers. That raises its cost from 2.4× to about 5.3× the plain mid-tier run ($0.44 against $0.08): it now does what the template says it does.
- **A pointer still gets followed.** Asked only "hire me someone who writes the product descriptions", with the team rule no longer loaded by default, both Opus and the mid tier opened the rule, wrote the hire card and created nothing. One run each.

## What this does not show

- Whether the template helps on work that is hard enough for a strong model to get wrong.
- Whether it helps across sessions — the thing it is built for. A plain assistant here always had the whole small codebase in view and never needed to remember anything.
- Whether the reviewers' objections made the code better in ways these tests do not look at. On T3 they produced fixes and an owner decision; the plain runs raised the same risk on their own.

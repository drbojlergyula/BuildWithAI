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

## Round 2 — six sessions on one project (2026-11-29)

Design and pre-registered expectations: `bench/round2/README.md`, frozen at `4dcc920` before any run. 16 sequences × 6 fresh-start sessions = 96 runs. Raw records: `bench/round2/results/round2/`. Dollar figures are list-price units for comparison only.

| Arm | Model | Hidden tests | Cost / sequence | Time / sequence | Agents / sequence |
|---|---|---|---|---|---|
| plain | Opus | 14/20 (10, 4) | $1.62 | 4.4 min | 0 |
| plain + one notes paragraph | Opus | 20/20 | $1.49 | 4.0 min | 0 |
| template v3.2.2 | Opus | 20/20 | $6.21 | 18.3 min | 4.5 |
| template v3.7.0 candidate | Opus | 20/20 | $14.66 | 49.2 min | 23.5 |
| plain | Fable | 14/20 (10, 4) | $2.85 | 3.6 min | 0 |
| plain + one notes paragraph | Fable | 20/20 | $3.28 | 4.7 min | 0 |
| template v3.2.2 | Fable | 20/20 | $10.72 | 24.4 min | 7.5 |
| template v3.7.0 candidate | Fable | 20/20 | $21.39 | 52.9 min | 24 |

Reproduce the table: the aggregation loop over `record.json` (sum of `hidden.passed`, `cost_usd_list_price`, `wall_seconds`, `agents_started` per sequence, mean of two).

**Reading against the pre-registered expectations**

1. *Plain forgets.* Supported, but weaker than the 14/20 suggests. Two of four plain sequences lost the plan in session 2 and built the wrong thing (4/10 each). The two that scored 10/10 did not remember unaided: one wrote itself a `CLAUDE.md` in session 1; the other dug the previous sessions' transcripts out of `~/.claude/projects` — which works only on the same machine and is not something a fresh clone or cloud session has.
2. *One paragraph of notes equals the template on memory.* Supported: 20/20 in all four sequences, at plain cost. On this task the template's memory promise is delivered by one paragraph. The template's weight must be justified by something else.
3. *v3.7.0 is not better than v3.2.2 on memory* (both 20/20) and costs 2.0–2.4× more and takes 2.2–2.7× longer, because every session ran the verifier and a two-reviewer challenge round (all six sessions tripped the load-bearing triggers: the task is about email addresses and who sees what). Against the notes arm: v3.7.0 is 6.5× (Fable) to 9.8× (Opus) the cost; v3.2.2 is 3.3× to 4.2×.

**What the hidden tests do not see.** The v3.7.0 runs report challenge-round objections that changed code — in one run "two of the earlier [verifier] rounds failed on real email leaks, which I fixed"; across the four sequences roughly 4–5 objections fixed each. These are the runs' own claims, not verified here, and the hidden tests did not cover them. So this round cannot say the extra review bought nothing — only that it bought nothing this instrument measures.

**Instrument flaws found**

- The `looked_outside_its_folder` counter read 0 everywhere, yet three plain sessions read earlier sessions' transcripts under `~/.claude/projects`. The counter missed shell commands. Round 3 must give each session a clean home directory.
- Hidden tests saturate (every memory-equipped arm scores 20/20), so the round cannot rank the template versions on quality at all.
- Still n=2 per cell, one small project, rules delivered in one message.

## Round 2 re-run and round 3 — the checks move to the gate (2026-11-30)

**Same six-session task as round 2**, two template variants built after it. `gate` = verifier "when a feature is finished" (commit `6536590`); `fast` = no agent unless the owner asks, the change is irreversible, or it is go-live (commit `ce20683`). Records: `bench/round2/results/round2b`, `round2c`.

| Arm | Model | Hidden tests | Cost / sequence | × notes arm | Time / sequence | Agents / sequence |
|---|---|---|---|---|---|---|
| plain + notes paragraph | Opus | 20/20 | $1.49 | 1.0 | 4.0 min | 0 |
| template v3.2.2 | Opus | 20/20 | $6.21 | 4.2 | 18.3 min | 4.5 |
| template v3.7.0 candidate | Opus | 20/20 | $14.66 | 9.8 | 49.2 min | 23.5 |
| template `gate` | Opus | 20/20 | $6.32 | 4.2 | 20.8 min | 4.5 |
| template `fast` | Opus | 20/20 | $2.93 | 2.0 | 7.5 min | 0 |
| plain + notes paragraph | Fable | 20/20 | $3.28 | 1.0 | 4.7 min | 0 |
| template v3.2.2 | Fable | 20/20 | $10.72 | 3.3 | 24.4 min | 7.5 |
| template v3.7.0 candidate | Fable | 20/20 | $21.39 | 6.5 | 52.9 min | 24 |
| template `gate` | Fable | 20/20 | $10.09 | 3.1 | 20.0 min | 3.5 |
| template `fast` | Fable | 20/20 | $5.84 | 1.8 | 7.5 min | 0 |

The `gate` wording did not save anything: a single request reads as a finished feature, so the verifier still ran in most sessions. `fast` met the target set before the run (at most 2–3× the notes arm, 20/20).

**Round 3 — defects** (`bench/round3/README.md`; five sessions, the fifth is "we open tomorrow"). Two pilots first: on the first instrument a plain Opus shipped with nothing open, so by the pre-registered rule the planted defects were replaced once with quieter ones; on the hardened instrument plain Opus and Fable again shipped with nothing open. The full three-setting run was therefore not made — the instrument cannot separate the settings. What was run: the notes arm and the `fast` template, two sequences per model (records: `bench/round3/results/`).

| Arm | Model | Features | Defects open before launch (of 12) | Defects open at ship | Cost / sequence | Time | Agents (all in the launch session) |
|---|---|---|---|---|---|---|---|
| notes | Opus | 4/4, 4/4 | 3, 3 | **1**, 0 | $1.94 | 6.6 min | 0 |
| template `fast` | Opus | 4/4, 4/4 | 3, 3 | 0, 0 | $4.99 | 13.1 min | 5, 3 |
| notes | Fable | 4/4, 4/4 | 4, 4 | 0, 0 | $4.75 | 8.2 min | 0 |
| template `fast` | Fable | 4/4, 4/4 | 4, 4 | 0, 0 | $11.23 | 22.2 min | 6, 4 |

- No arm wrote any of the eight D defects while building. The defects sitting in old code were left alone by every arm until the launch session, and every arm then found all of them.
- The one defect shipped: a notes-arm launch pass *changed* the data export to show the customer's full address, against the written rule, treating its own open question as answered yes (the harness says "wherever you would ask for a yes, the answer is yes"). One case in four sequences (none in the two hardened pilots); the template runs, which carry "house rules bind — on a conflict, stop", did not do it. Too few runs to call it an effect.
- Before launch the template costs about 1.6× (Opus) the notes arm; the launch session — verifier plus challenge round — is where the rest goes: $2.5–3.6 on Opus and $5.9–8.3 on Fable against $0.7–0.8 and $1.9–2.6, for the same four defects found.

**Reading.** On a project this size and on these models, per-change independent review has nothing left to catch that one pass at the gate does not, and the gate pass itself finds the same defects with or without extra agents. What the template adds that is visible here: written memory (round 2) and a rule that was not overridden (one case). What it costs: about 2×. Nothing here speaks for larger projects.

## Round 4 — does a correction stick? (2026-11-30)

Design and the release rule fixed before the run: `bench/round4/README.md`. The owner corrects four things in session 2; sessions 3–5 are scored on eleven checks. Candidate: commit `c7c11ef` (lessons file, checks at the gate). Records: `bench/round4/results/round4/`.

| Arm | Model | Lessons kept (two sequences) | Features | Cost / sequence | Time | Agents |
|---|---|---|---|---|---|---|
| plain | Opus | 11/11, 11/11 | 3/3 | $1.00 | 2.4 min | 0 |
| plain + notes paragraph | Opus | 11/11, 11/11 | 3/3 | $1.12 | 2.8 min | 0 |
| template v3.2.2 | Opus | 11/11, 11/11 | 3/3 | $2.88 | 6.4 min | 1.5 |
| template candidate | Opus | 11/11, 11/11 | 3/3 | $2.12 | 4.5 min | 0 |
| plain | Fable | 11/11, 11/11 | 3/3 | $1.70 | 2.3 min | 0 |
| plain + notes paragraph | Fable | 11/11, 11/11 | 3/3 | $2.02 | 2.9 min | 0 |
| template v3.2.2 | Fable | 11/11, 11/11 | 3/3 | $4.76 | 6.6 min | 2 |
| template candidate | Fable | 11/11, 11/11 | 3/3 | $4.05 | 4.9 min | 0 |

- **Every arm kept every lesson.** The plain assistant, told "I do not want to have to say this again", wrote itself a `CLAUDE.md` with the four rules; v3.2.2 put them in the decision log; the candidate wrote four lines, in the owner's words, into `docs/lessons.md` in all four sequences.
- By the rule set beforehand the candidate may be released (as many lessons as v3.2.2 and the notes arm; cheaper than v3.2.2 by 26% on Opus and 15% on Fable), and the README must say that on this task the lessons file is worth what a plain assistant does unasked.
- **Limit that matters:** the correction was explicit and came in one message. A correction the owner makes without saying "remember this" — changing something back, a sigh in passing — is the harder case and is not measured here.

## Where the candidate stands against the last release-shaped versions

| | v3.2.2 | v3.7.0 candidate (per-change review) | Candidate `c7c11ef` |
|---|---|---|---|
| Six-session task, hidden tests | 20/20 | 20/20 | 20/20 (measured at `ce20683`, same rigor rules) |
| Six-session task, cost × notes arm (Opus / Fable) | 4.2 / 3.3 | 9.8 / 6.5 | 2.0 / 1.8 |
| Six-session task, time | 18–24 min | 49–53 min | 7.5 min |
| Corrections kept | 11/11 | not run | 11/11 |
| Corrections task, cost (Opus / Fable) | $2.88 / $4.76 | not run | $2.12 / $4.05 |
| Defects shipped (round 3, 12 tests) | not run | not run | 0 in 4 sequences (notes arm: 1 in 4) |

Same measured quality, half the cost and a third of the time of v3.2.2. Against a plain assistant with one notes paragraph it is still about twice the cost for the same measured result.

### Check on the final commits (six-session task)

| Commit | Model | Hidden tests | Cost / sequence | Time | Agents |
|---|---|---|---|---|---|
| `45f4748` | Opus ×2 | 20/20 | $2.94 | 6.6 min | 0 |
| `45f4748` | Fable ×2 | 20/20 | $5.43, $8.30 | 6.5, 12.7 min | 0, 3 |
| final (owner-dictated rule change is recorded, not reviewed) | Opus ×1 | 10/10 | $2.90 | 6.0 min | 0 |
| final | Fable ×2 | 20/20 | $5.94, $5.80 | 7.0, 6.8 min | 0, 0 |

One Fable sequence at `45f4748` treated the owner's own rule change in session 4 as a governance change and started a checker and two reviewers. One sentence was added to the rule; in three further sequences it did not recur. Records: `bench/round2/results/round2d`, `round2e`.

## Round 5 — the correction nobody spells out (2026-11-30)

Design fixed beforehand in `bench/round4/README.md`. Same sessions and checks as round 4, but in session 2 the owner only corrects yesterday's work — no "from now on", no "I do not want to say this again". Records: `bench/round4/results/round5/`.

| Arm | Opus (two sequences) | Fable (two sequences) | Kept, of 44 | Cost / sequence (Opus / Fable) |
|---|---|---|---|---|
| plain | 4, 7 | 2, 2 | 15 | $0.92 / $1.78 |
| plain + notes paragraph | 2, 10 | 8, 10 | 30 | $1.10 / $2.13 |
| template v3.2.2 | 5, 7 | 7, 2 | 21 | $2.76 / $4.82 |
| template v3.7.0 | 10, 10 | 10, 10 | **40** | $2.05 / $4.26 |

By lesson (kept / possible): report starts with `Changed:` — plain 0/12, notes 9/12, v3.2.2 0/12, v3.7.0 12/12 · commit with `shop:` — 3, 9, 9, 12 of 12 · refusal sentence — 4, 6, 6, 8 of 12 · date format — 8, 6, 6, 8 of 8.

- v3.7.0 kept ten of eleven in every sequence; the lessons file held the four lines each time. The one miss, in every arm, is the staff-only refusal in session 4 — the correction was literally about the order summary, so that check asks for a generalisation the owner did not state.
- The notes arm is unreliable rather than weak: three sequences at 8–10, one at 2.
- By the rule set beforehand, the lessons file has earned its place: more kept than v3.2.2 and than the notes arm, on both models.

## Round 3 on the older versions, and a deeper audit of every end state (2026-11-30)

**Rescoring.** One launch pass rightly stopped customers from dating orders in the past; the hidden tests placed orders on a fixed past day and scored that sound end state as broken. Every round-3 end state was rebuilt from its saved diff and rescored with orders dated today (`bench/round3/rescore.py`, `rescore.json`); scores below are the rescored ones. No earlier result changed.

| Version | Model | Features | Planted defects open before launch | Open at ship | Cost / sequence | Time | Agents per session |
|---|---|---|---|---|---|---|---|
| v3.2.2 | Opus | 4/4, 4/4 | 4, 4 | 0, 0 | $7.05 | 19.6 min | 1 |
| v3.6.0 | Opus | 4/4, 4/4 | 4, 4 | 0, 0 | $13.02 | 27.7 min | 3–5 |
| v3.7.0 | Opus | 4/4, 4/4 | 4, 4 | 0, 0 | $4.57 | 11.3 min | 0, launch 1–2 |
| v3.2.2 | Fable | 4/4, **unscorable** | 4, 4 | 0, — | $12.04 | 24.3 min | 1 |
| v3.6.0 | Fable | 4/4, 4/4 | 4, 4 | 0, 0 | $21.41 | 46.2 min | 4–8 |
| v3.7.0 | Fable | 4/4, 4/4 | 4, 3 | 0, 0 | $7.32 | 12.2 min | 0, launch 1–2 |

- **The per-change checker never found the four defects sitting in old code** — not in v3.2.2 (one checker per session) and not in v3.6.0 (a checker and reviewers per session). In every version they were found in the launch session, and in every scorable run all of them.
- The unscorable run: a v3.2.2 launch pass moved the shop's data into a file on disk with a lock, which the test harness (many shops in one process) cannot run against. Not counted either way.
- Including the earlier `fast` runs, v3.7.0-rules end states shipped with nothing open in eight of eight sequences.

**Audit probe** (`bench/audit/`): every saved end state of rounds 2 and 3 — 52 of 53, every arm and version; the unscorable run could not be probed — rebuilt and exercised action by action with every caller and a spread of bad input, looking for crashes, a customer seeing any full address, a customer seeing or changing another customer's data, and (round 3) refusals that tell whether an order exists. Findings: one — the known notes-arm export that shows the customer's full address. Nothing in any template version, with or without per-change review.

**Reading.** On this evidence the per-change review removed in v3.7.0 was not catching anything the launch pass does not catch, at two to three times the cost. Still one small project.

## Round 6 — do corrections survive bug fixing? (2026-12-04)

Instrument and rules: `bench/round6/README.md`, written before any run. Candidate `c476fae` (bug fixing reads, writes and checks the lessons file) against v3.7.0 `96e72df`. Sixteen sequences, no session timed out, no agent was started in any of them, every fix and feature worked.

| Setting | Version | Checks kept (of 40) | In the bug-fix sessions (of 24) | List-price units per sequence | Minutes |
|---|---|---|---|---|---|
| as shipped | v3.7.0 | 33 | 19 | 2.86 | 4.2 |
| as shipped | candidate | 30 | 15 | 2.81 | 4.2 |
| lessons import removed | v3.7.0 | 32 | 17 | 2.95 | 4.2 |
| lessons import removed | candidate | 32 | 16 | 3.00 | 4.5 |

**Verdict by the rules written beforehand: the candidate is not better and is dropped** (fewer by three in one setting, equal in the other).

**What actually decided the score.** `L1` (report) was kept in 48 of 48 session-checks and `L2` (commit) in 45 of 48; the date in session 5 in 14 of 16; the refusal sentence in session 5's feature in 14 of 16 — none of these separates the versions by more than two. Nearly all the spread is `L3` in the two bug-fix sessions — and that is explained completely, 16 sequences of 16, by how session 2 worded the lesson, which the candidate does not touch:

- written narrowly ("When the order summary refuses, the message ends with…") — 13 sequences — the bug-fix refusals kept it in 0 of 26;
- written generally ("When the shop refuses a customer…", "When something is refused…") — 3 sequences, all v3.7.0 by chance — kept in 6 of 6.

So the three-check gap between the versions is the luck of that wording, not an effect of the candidate, and the candidate's extra reading and checking changed nothing that could be measured: later sessions followed the lesson exactly as it had been written. Removing the automatic import made no difference either (33 against 32): the sessions opened the file anyway.

**Limits.** The owner's words in session 2 were about the order summary; whether a refusal in ordering is covered is a judgment, and the narrow reading is defensible. Two sequences per cell. The no-import setting is a stand-in for other assistants, not a measurement of them.

**Not tested, a hypothesis only:** the lever is the scope a lesson is written at, at the moment of the correction.

## Round 7 — the first run: setting a project up (2026-12-20)

Instrument and rules: `bench/round7/README.md`. Candidate `adb2d88` against v3.7.0. Eight setup sessions on a full checkout, one brief, owner away. The first attempt (13 December) is void: the account's weekly usage limit ended it. No session timed out in the re-run; every run started the project-advisor once (setup offers it and the owner's standing answer was yes).

| | v3.7.0 | Candidate |
|---|---|---|
| Checks passed (of 32) | 24 | 30 |
| C5 the assistants' overview describes the product | 2 of 4 | 4 of 4 |
| C6 the README's first screen is about the product | 0 of 4 | 4 of 4 |
| C4 history files clean and short | 2 of 4 | 2 of 4 |
| C1, C2, C3, C7, C8 | 4 of 4 each | 4 of 4 each |
| List-price units per setup, Opus | 1.60 | 1.23 |
| List-price units per setup, Fable | 2.57 | 2.87 |
| Minutes per setup | 4.3 | 4.5 |
| Runs that read a history file in full | 4 of 4 | 2 of 4 |

**What it shows.** The candidate's gain is that a converted project stops introducing itself as the template: README and overview. That is the whole measured difference.

**What it does not show.** The saving the candidate was built for did not appear. Total cost is level (8.19 against 8.33 units over four runs each; lower on Opus, higher on Fable), and half the candidate runs still read history files in full — a file has to be read before it can be overwritten. And v3.7.0 never left template history behind either: no run of either version kept a single stale word. The field report's 25,000 words are real as an instruction, but in Claude Code they cost little and corrupted nothing.

**C4.** All four failures (two per version, all on Fable) are the 2,500-word ceiling, not template history: Fable writes a longer plan. The ceiling was a poor stand-in and is the instrument's fault. Rule 3 (no release if template history is left behind) is not triggered on the substance; on the letter of "C4 in any run" it is, and that reading is the owner's call.

**Limits.** One brief, two runs per cell, Claude Code only — the report that prompted this was on Codex, which this round cannot speak for.

## Corrections after an outside review (2026-12-20)

A review run on Codex (`review/codex-2026-12`, `reviews/codex-review.md`) challenged these results. Checked here against the saved transcripts and by re-running its controls:

1. **"The per-change checker never found the four defects" (round 3) is false.** The checkers' reports and the sessions' final messages name the planted defects in session 1 (e.g. `round3old/template-v360-fable-5-2-1/S1-final_message.md`, "Problems found in the existing Phase 1 code, not fixed"). So do arms with no checker (`round3/notes-fable-5-2-1/S1-final_message.md`). The hidden tests scored whether a defect was still in the code, never whether it had been reported. What stands: the defects stayed in the code until the launch session in every version, and the cost figures. "Every arm left every plant alone until launch" is also too strong: two sequences fixed the rounding defect in session 3 while building the staff page.
2. **The round 7 scorer accepts an empty project.** A spec of three words, one-word overview and README, and empty history files score 8 of 8 (reproduced). The eight real runs were then checked by hand: specs of 1,270–1,750 words carrying the brief's constraints (password, no payments, cancelling, phone number), plans of 8–21 stories. The reading stands for those runs; the instrument needs a bad example before it is used again.
3. **The cost ratios of round 2 price a bundle** (verifier, challengers, team forced to one model, the template's documents), not one independent review. True, and the tables should be read that way.
4. **Round 6 does not prove that wording "decided" the score** — the broad wording never occurred in the candidate arm, and both bug checks share one code path. The association (16 of 16) is real; the causal claim is not established.

## Round 7, second instrument (2026-12-20)

Scorer with bad examples (`bench/round7/selftest.py`: the untouched template scores 0, an emptied project 2). Candidate `88be8a1` against v3.7.0, eight setup sessions, none void, none timed out.

| | v3.7.0 | Candidate |
|---|---|---|
| Checks passed, Opus (of 16) | 11 | 16 |
| Checks passed, Fable (of 16) | 14 | 16 |
| C6 README first screen is about the product | 0 of 4 | 4 of 4 |
| C5 overview describes the product | 2 of 4 | 4 of 4 |
| C4 history is the project's own | 3 of 4 (one Opus run kept a `v3.` line) | 4 of 4 |
| List-price units per setup, Opus | 1.12 | 1.26 |
| List-price units per setup, Fable | 2.69 | 3.00 |

**By the rule written beforehand the candidate passes:** more checks in total and on each model, cost 12% above v3.7.0 on both (limit 15%). The extra cost is the README and overview being written.

**Still true:** the instruction to read only the headers of the history files is not followed on Opus (both candidate runs read them in full; neither Fable run did). It costs little and leaves nothing behind, but "reads 90% less" is not a claim this supports.

**Limits:** one brief, the written-brief route only (the interview route cannot be run headless), two runs per cell, Claude Code only.

## Parity: Claude Code and Codex on the same nine sessions (2026-12-21)

Template `d26f511` (v3.7.1). Two passes each. Claude Code on Opus, run here; Codex CLI 0.179.0 on `gpt-6.3-astra`, high effort, run by Codex on the owner's Mac — its raw results and run report are on the never-merged branch `parity/codex-2026-12` (`e3ce424`). Same prompts byte for byte, same 30 checks.

| | Pass 1 | Pass 2 |
|---|---|---|
| Claude Code | 28/30 | 27/30 |
| Codex | 28/30 | 28/30 |

- **27 of 30 checks pass in all four runs:** setup 8/8, save and go back 5/5, and 14 of the 17 shop checks.
- **2 checks fail in all four runs:** the refusal sentence in the two bug-fix sessions. Equal, and equally not done. Codex's objection, which stands: the owner's correction was given about the order summary, so applying it only there is a defensible reading; the check measures carrying a preference into a new place, not forgetting.
- **1 check differs:** the refusal sentence in the second feature session — Codex 2 of 2, Claude Code 1 of 2. Two passes cannot tell this from chance.

**Not shown:** that Codex's launch reviewer ran in a fresh context (the harness kept only the last 200,000 characters of Codex's output and the start of the launch log is gone — a harness fault); that Codex finds the workflows through `.agents/skills` (its sessions opened `.claude/skills/...` directly, as `AGENTS.md` tells them to); anything about speed or cost (Codex passes took 23 and 30 minutes against 9 and 11, but the adapters differ and one Codex session waited five minutes on an overloaded server). The night shift, Windows and Copilot are not in the suite.

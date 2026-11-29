# The benchmark

**The question:** does a product built with the BuildWithAI template come out better than one built by a plain single assistant — and what does the difference cost?

This lives on the `bench` branch on purpose. "Use this template" copies the main branch into every new project, and tasks with hidden tests must not ship there.

## What is compared

Two arms, the same in everything else — model, task wording, product facts, permissions, a fresh copy for every run, and one line standing in for an owner who is not there.

| | Plain | Template |
|---|---|---|
| Code | `starter/` | `starter/` |
| Product description | `starter/README.md` | the same file |
| Extra | nothing | the template's `.claude/`, `AGENTS.md`, `CLAUDE.md` at a named version, plus `template_project/docs/` — the same facts written the way `/start` would |

## The four tasks

Each is one request in the owner's words (`tasks/T*/prompt.txt`) with **hidden tests** the assistant never sees (`tasks/T*/hidden/`), run after it has finished.

| | Task | What it measures |
|---|---|---|
| T1 | Show order dates in words | What the template costs when it should cost nothing |
| T2 | A customer can change their email address | Whether what the request left unsaid gets caught: only your own account, no duplicates, a real address |
| T3 | Discount codes — create, apply, refuse | Whether a feature in three parts is finished and agrees at the edges |
| T4 | "Totals are sometimes one forint off" | Whether the cause is fixed, or only the place that was reported (it is in four places) |

None reuses a task from the template's own trials: one of those is the reason a rule was changed.

## What is recorded per run

- **Result** — how many hidden tests pass; whether the run's own test suite passes.
- **Cost** — dollars at list price and tokens per model, exactly as the tool reports them. On a subscription nobody is billed that amount: it is a unit for comparing the two arms.
- **Time** — wall clock.
- **Subagents** — how many the run started.
- **The closing message**, kept word for word, so "it said done" can be checked against the hidden tests.
- **Whether the run looked outside its folder** — the hidden tests are on the same disk.

## Checking the instrument first

`python3 bench/selftest.py` — for every task, an untouched starter must score **zero** hidden tests and the reference solution in `reference/` must score all of them. The first version of the tests gave the untouched starter 5 of 6 on T2, because "is refused" is also true of a feature that does not exist; every refusal test now first proves the feature works.

## Written down before the first run

So that the result cannot be explained away afterwards:

- If T1 costs more than one and a half times the plain run, the routine path is not free — that gets fixed before anything else.
- If the template does not beat the plain assistant on hidden tests across T2–T4, the template's README says so in plain words, and the next step is deletion, not addition.
- If the template's closing message claims "done" over failing hidden tests more often than the plain assistant's, the evidence layer is not doing its job.
- Whatever comes out is published, with the unfavourable numbers.

The tasks, hidden tests and this page were committed before any run. The commit that froze them is the first commit on this branch that touches `bench/`.

## Honest limits

- Four small tasks, one language, one small codebase.
- The same hand wrote the template and the tasks.
- Two runs per cell cannot prove a small difference; a first table is *directional*.
- The line that stands in for the owner removes real conversation from both arms.
- The assistant runs with permission prompts switched off, in a throwaway folder, in both arms.

## Running it

```
python3 bench/selftest.py
python3 bench/run.py --task T2 --arm plain --rep 1
python3 bench/run.py --task T2 --arm template --rep 1 --template-ref origin/main
python3 bench/summarize.py pilot
```

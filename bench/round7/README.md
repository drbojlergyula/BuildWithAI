# Round 7 — the first run: setting a project up

A first-use field report (Codex, 13 December 2026) found that setup has a new user's assistant read the template's own history — about 25,000 words in the eight files setup names — and that the converted project keeps template wording. The candidate (`adb2d88`) has setup read the shapes and the headers only, write the history files whole, name the real overview section and replace the README.

One headless session per run: a full checkout of the template at the ref, the brief in `BRIEF.txt` (owner away), nothing built. Arms: v3.7.0 and the candidate, Opus and Fable, two runs each: eight runs.

**Checks on the converted project, eight:** C1 the untouched-example marker is gone from the spec · C2 the house-rules marker is gone and the example rules are replaced · C3 the spec is about the barbershop · C4 no template history left in the decision log, changelog, brainstorm or status (none of: `v3.`, `benchmark`, `challenge round`, `night-shift`; `v2.` is not used because setup itself plans a "v2.0+" milestone) and those four files together are under 2,500 words · C5 `AGENTS.md` no longer introduces the repository as a starter template · C6 the README's first screen is about the product · C7 lessons and ledger hold no template rows · C8 the template validator still passes on the project.

Also recorded: list-price units, minutes, input tokens, and how many of the four history files were read in full.

## Decided before any run

1. The candidate is released only if it passes at least as many checks as v3.7.0 in total, fails none that v3.7.0 passes on both models, and costs no more.
2. C5 and C6 are new promises of the candidate; v3.7.0 failing them is expected and is not counted as the candidate "winning" unless C1–C4, C7 and C8 also hold.
3. If the candidate leaves template history behind (C4) in any run, it is not released as it stands.

## First attempt void (13 December)

Five of the eight sessions ended in under a minute with the account's weekly usage limit, and the other three ran into it; none of it is counted (`results_invalid_usage_limit/`). One check was corrected before the re-run, from what the void run showed: `challenge round` is dropped from the stale-history words, because a real project plan may rightly name it for an irreversible story. The rules above are unchanged. A run whose final message is a usage-limit notice is void and repeated.

## Second instrument (20 December), after an outside review

The review showed the first scorer gave an emptied project 8 of 8. The results under `results_first_scorer/` stay as they were recorded; they are not used for a release.

The checks now ask for substance, and `selftest.py` holds the bad examples (the untouched template scores 0, an emptied project 2 — its marker is gone and the validator passes, which is true of it): C2 real house rules that mention cost · C3 a spec of 300 words or more carrying the brief's five constraints (password, cancelling, no payments, phone number, no customer sign-in) · C4 history files free of template words **and** holding the project's own decisions and first changelog entry · C5 the overview describes the product and the core's sections are intact · C6 a README first screen of 40 words or more about the product · C7 a plan with at least four items · C8 a validator pinned at v3.7.0, not the project's own copy. The 2,500-word ceiling is gone.

Candidate: `88be8a1` (setup writes the same files on both routes; the other fixes of that commit do not bear on setup). Against v3.7.0, Opus and Fable, two runs each.

**Decided before the run:** the candidate is released only if it passes at least as many checks as v3.7.0 in total and on each model, and costs no more than 15% above it. A check the candidate fails in both runs of a model is looked at by hand before anything is released.

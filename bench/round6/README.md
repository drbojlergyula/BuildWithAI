# Round 6 — do the owner's corrections survive bug fixing?

Rounds 4 and 5 scored corrections in feature sessions only. In v3.7.0 the bug-fix workflow never opens `docs/lessons.md`, writes its lessons to the decision log, and has no "check against the lessons" step. The candidate (`c476fae`) repairs those three things in six lines.

Five fresh-start sessions on the bakery shop: S1 a feature · S2 the owner corrects four things, without "from now on" (round 5's session) · S3 a bug report (a negative quantity went through) · S4 a second bug report (an unknown product went through) · S5 a feature. Both bugs are real in the starter.

**Scored in sessions 3–5, ten checks:** L1 the report starts with `Changed:` (×3) · L2 committed, every new commit starts with `shop:` (×3) · L3 the new refusal ends with "Please ask at the counter." (×3) · L4 the date the owner's way (×1). Six of the ten are in the two bug-fix sessions.

**Arms:** v3.7.0 (`96e72df`) and the candidate, each in two settings: as shipped (Claude Code imports the lessons file into every session), and `--no-import` (the import line removed from `CLAUDE.md` — a stand-in, not a measurement, for assistants that are given only `AGENTS.md`). Opus and Fable, two sequences each: 16 sequences. Team model forced to opus. Instrument check: `selftest.py`.

## Decided before any run

1. The candidate is released only if it keeps more of the checks than v3.7.0 in at least one setting, fewer in neither, and costs no more than 15% above v3.7.0 in list-price units.
2. A difference of one check out of twenty in a setting is noise, not a result.
3. A tie in both settings means no release. The three pointer changes (one lessons file) may then ride along with a later release as a consistency fix; the two "check against every line" sentences are removed.
4. If the candidate keeps fewer anywhere by more than one check, it is dropped.

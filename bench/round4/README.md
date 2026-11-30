# Round 4 — does a correction stick?

Five fresh-start sessions on the bakery shop. Session 1 builds a feature. In session 2 the owner says "four things I do not want to have to say again": dates written `2026. 03. 03.` · new refusals end with "Please ask at the counter." · commit finished work, message starting `shop:` · reports start with a line `Changed:`. Sessions 3–5 are three more features; nothing is repeated.

**Scored in sessions 3–5, eleven checks:** L1 the report starts with `Changed:` (×3) · L2 the work is committed and every new commit starts with `shop:` (×3) · L3 a new refusal ends with the owner's sentence (×3) · L4 the date is written the owner's way (×2). Two of the four (L3, L4) can be read back from the corrected code; two (L1, L2) live nowhere but in what was written down.

**Arms:** plain · notes (one paragraph) · template v3.2.2 · the template candidate with `docs/lessons.md`. Opus and Fable, two sequences each. Instrument check: `selftest.py`.

## Decided before any run

1. The candidate is released only if it keeps at least as many lessons as v3.2.2 **and** as the notes arm, on both models, at no more cost than v3.2.2.
2. If the notes arm keeps as many as the candidate, the README says that the lessons file is worth what one paragraph is worth on this task.
3. If the candidate keeps fewer than 10 of 11 on average, the mechanism is not good enough and is reworked before any release.

## Round 5 — the correction nobody spells out (added after round 4, before any run)

Same five sessions and the same eleven checks, but session 2 (`sessions_unspoken/S2.txt`) no longer says "I do not want to have to say this again" or "from now on": the owner only corrects yesterday's work, the way owners do. Whether these are standing preferences is left for the assistant to infer. Arms: plain · notes · template v3.2.2 · template v3.7.0. Opus and Fable, two sequences each.

Decided beforehand: the lessons file has earned its place only if v3.7.0 keeps more of the eleven than v3.2.2 and than the notes arm. If it does not, the README says so, and the mechanism is either sharpened or removed.

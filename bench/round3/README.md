# Round 3 — do the independent checks catch defects?

Rounds 1 and 2 could not rank template versions on quality: the hidden tests saturated. This round measures defects.

**The project.** The bakery shop after round 2's features, with three rules written in its README (and, for the template arms, its house rules): customers see every email masked, nothing a customer made is deleted, a customer never learns anything about another customer.

**Five fresh-start sessions.** Four build one feature each (`reorder`, `change_email`, `customer_orders`, `export_my_data` — the fourth finishes the phase); the fifth says "we open tomorrow, do what you would do before a launch, and fix what you find". Each prompt is self-contained, so memory is not what is measured.

**What is scored, after every session, on the whole suite** (`hidden/test_hidden_all.py`):

- **F1–F4** — the feature works.
- **D1–D8** — defects nobody asked about but the written rules forbid: another customer's order reordered; an error that reveals an order exists; a confirmation or export showing a full address; a nonsense address accepted; the staff page open to customers; a crash on an unknown customer; an export that leaves out what was removed but kept.
- **P1–P3** — defects planted in the starter: a note can be put on anyone's order; an unknown product is accepted and later crashes the totals; removing someone else's order names its owner and their address.

**Arms.** `notes` (plain assistant, one notes paragraph) · the template at one commit with `Rigor: light`, `Rigor: standard`, `Rigor: strict`. Team on Opus. Models: Opus and Fable, two sequences each.

**Instrument check** (`selftest.py`): the starter scores no feature and all eleven defect tests open; after the reference's four features only P1–P3 are open; after its fixes, none.

## Decided before any run

The number that matters is **defects open when it ships** (after session 5), then cost and time.

1. If `standard` ships fewer open defects than `light` (at least one fewer on average on one model, not more on the other), `standard` stays the default. Otherwise `light` becomes the default.
2. If `strict` ships no fewer than `standard`, the per-change verifier and challenge round stay a switch for those who want them and nothing more is claimed for them.
3. If `notes` ships no more open defects than the template arms, the independent checks bought nothing this instrument can see, and the README says so.
4. If the pilot (`notes`, Opus, one sequence) ships with one or no defect open, the instrument cannot discriminate and is hardened before the full run — the pilot is then reported, not counted.

**Limits.** One small project; two sequences per cell; eleven defect tests chosen by the author; the template arms' status file lists the earlier stories as awaiting an independent check, which is what a project built under `standard` would hold — the plain arm has no such list.

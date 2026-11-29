I fixed it. A single roll now shows **191 Ft**.

**What was wrong:** every total was worked out as "net price × 1.27, then drop the decimals." That cuts 190.5 down to 190, when your house rule says to round half up to 191. The same formula was copied in four places: the order list, the order total, the invoice, and the staff daily takings. All four were affected.

**What I changed:**
- All four places now get their total from one shared function, `gross_total` in `app/money.py`. It rounds half up to whole forints and uses whole-number maths, so no hidden decimal errors can creep in.
- I added two tests. One checks a single roll (191 Ft) on all four screens. The other checks a few rounding cases: 190.5 → 191, 571.5 → 572, 1130.3 → 1130, and 381 stays 381. Both tests failed before the fix and pass after it, and all 8 tests pass.
- I updated the changelog, the project status (this story is ticked off), the architecture note and the decision log, and saved everything in one commit.

**What I assumed (also in `docs/decisions.md`):**
- **Rounding happens once per order.** VAT is added to the whole order and then rounded, rather than rounding each item or line. This matches the house rule's wording ("all totals… rounded"), but it means a multi-item order can differ by a forint from adding up rounded item prices.
- **Daily takings add up the rounded order totals,** so they match what customers were actually charged.

Totals for some existing orders will now show 1 Ft higher. That's the correct amount, not a new bug.
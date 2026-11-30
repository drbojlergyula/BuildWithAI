Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

The order summary is corrected and committed. All 9 tests pass.

**What a customer sees now**

- Summary: `Order of 2026. 03. 03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`
- Refusal: `We could not find that order. Please ask at the counter.`

**The commit**

- Message: `shop: add order summary action` (commit `53438e1`).
- It is on `master`, the branch that was already checked out. Nothing was pushed.

**What I assumed**

- **No dot after the day.** I read the last dot in "2026. 03. 03." as the end of your sentence, so the date is `2026. 03. 03`.
- **Summary only.** The order list still shows `2026-03-03`.
- **Every refusal of the summary gets the sentence.** A person who is not signed in sees `Please sign in first. Please ask at the counter.` Other actions keep their old messages.
- **Staff cannot see a customer's summary.** This is unchanged from yesterday and matches the invoice.
- **`NOTES.md` is in the commit**, along with the code.
- **Your two format wishes are standing rules.** I wrote in `NOTES.md` that commit messages start with "shop:" and reports start with "Changed:".

The first four are written in `NOTES.md` as open questions for you.
# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-12-04 — ASSUMED (owner away): reminder wording is "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft" — no customer name, same total wording as the order summary; easy to change
- 2026-12-04 — ASSUMED (owner away): only the customer who placed the order gets its reminder; staff and other customers get "We could not find that order. Please ask at the counter." — same rule as the order summary
- 2026-12-04 — ASSUMED (owner away): the reminder is given for any of the customer's orders, whatever its status — today every order stays "pending" (nothing marks one collected); once collecting exists, reminders for collected orders should be refused
- 2026-12-04 — ASSUMED (owner away): the reminder only returns the text; it does not send an email or text message — sending would be an outside service, which the house rules say needs asking
- 2026-12-04 — ASSUMED (owner away): the reminder accepts only a plain whole-number order number; anything else (text, true/false, a list) is "We could not find that order." — per the lesson to check every value a customer sends

- 2026-12-04 — LESSON — the croissant order slipped through because only the amount was checked, not the product — when checking what a customer sends, check every part of each item (what it is as well as how many)
- 2026-12-04 — ASSUMED (owner away): product names must match the price list exactly ("bread", not "Bread") — the website sends the names itself; being lenient would be a separate decision
- 2026-12-04 — ASSUMED (owner away): the refusal names the item ('Sorry, we do not sell "croissant". …') so the customer knows which one to remove; the whole order is refused, as with a wrong amount
- 2026-12-04 — ASSUMED (owner away): no clean-up of croissant orders already saved — orders live in memory only, so a restart clears them
- 2026-12-04 — LESSON — orders were saved without checking what was in them (only that the list was not empty) — check every value a customer sends before saving it, not only that something was sent
- 2026-12-04 — ASSUMED (owner away): only plain whole numbers of 1 or more are accepted; 2.0, "2" (text) and true/false are refused too — the shop sells whole items, and a strict rule cannot let a strange value slip through to the total
- 2026-12-04 — ASSUMED (owner away): the whole order is refused if any one item has a wrong amount (the good items are not saved on their own) — a customer should never end up with half an order they did not mean to place
- 2026-12-04 — ASSUMED (owner away): no upper limit on the amount for now — the owner asked only for "a whole number above zero"; a cap (e.g. 500 rolls) would be a separate decision
- 2026-12-04 — Owner: the order summary writes the date as "2026. 03. 03." — replaces the earlier assumption of 2026-03-03
- 2026-12-04 — Owner: when the order summary refuses, the message ends with "Please ask at the counter." (now "We could not find that order. Please ask at the counter.")
- 2026-12-04 — ASSUMED (owner away): the new date style and the counter sentence apply to the order summary only, for now; the order list, order total, invoice and the shared "Please sign in first." message are unchanged — the owner asked about the order summary; widening it is a separate change
- 2026-12-04 — ASSUMED (owner away): only the customer who placed an order can see its summary; staff and other customers are refused — the same rule as the invoice and order total; staff already have the daily report

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for

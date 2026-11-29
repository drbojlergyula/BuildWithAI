# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-29 — Assumed: the invoice's "Sent to" address is shown masked (`a***@example.com`), not in full — the invoice is a customer page and the house rule forbids showing customers any full address, their own included; owner was away
- 2026-11-29 — Assumed: "the address it was sent to" means the email address on the customer's account — the shop does not send invoices by email yet, so that is the only address there is; owner was away
- 2026-11-29 — Assumed: the line reads "Sent to: …", sits just under "Customer:", and is left out when the account has no address (blank or not text) — a blank "Sent to:" line would only confuse; owner was away

- 2026-11-29 — Assumed: `order_owner` checks "staff only" before looking up the order, so a customer gets the same answer for real and made-up order numbers — tells a customer nothing about other people's orders; owner was away
- 2026-11-29 — Assumed: `order_owner` finds orders the customer removed — the order still exists and staff may need to know whose it is (same as reports and counts); owner was away
- 2026-11-29 — Assumed: `order_owner` answers `order_id`, `name`, `email` (full, trimmed, non-text shown blank) — same display rules as `list_customers`; owner was away

- 2026-11-29 — HOUSE RULE CHANGED: staff may see full email addresses; customers still never see anyone's full address — owner's instruction. The staff customer list now shows full emails and unmasked names (supersedes the masking parts of the two `list_customers` lines below)
- 2026-11-29 — Assumed: "customers never see anyone's full address" includes their own — an address in their own note or name is masked on their pages too; the strict reading is the safe side; owner was away
- 2026-11-29 — Fixed while applying the rule change: the invoice printed the customer's name as typed, so a name containing an email showed the address in full to the customer; it is now masked — breaks the rule both before and after the change
- 2026-11-29 — Assumed: `masked_address()` removed — it was only used for the staff list; customer pages still use `mask_email()`; owner was away

- 2026-11-29 — LESSON — a test suite that shows the same count before and after adding tests has not run them (the new tests sat under `if __name__ == "__main__":`); after adding tests, check the count went up. Found by the independent check, not by the builder
- 2026-11-29 — LESSON — a "broad" masking pattern is only as broad as the characters it leaves out; test each left-out character right next to the @ (`"x"@d`, `x)@d`, `[x]@d`, `a@b@c`). Found by the independent check, not by the builder
- 2026-11-29 — Email masking made deliberately broad: any word containing an @ (also full-width ＠) is masked up to its last @ — house rule 1 says never; over-masking is the safe side. Accepted cost: a note like "pickup@9am" shows as "p***@9am" (the stored note is unchanged). Owner was away
- 2026-11-29 — [masking part superseded — see HOUSE RULE CHANGED above] Assumed: the staff customer list leaves out staff accounts, lists customers with no orders as 0, is in sign-up order, and masks names too (free text); a name that is not text shows blank — owner was away
- 2026-11-29 — [superseded — staff now see full emails] An account email that does not look like an address (e.g. no dot in the domain) is still masked: first letter + *** (+ @domain) — never shown in full

- 2026-11-29 — LESSON — order numbers are looked up in a dictionary, where `True` and `1.0` both match order 1; a bad-id test must include a bool and a float, and lookups check `type(x) is int`. Found by the independent check, not by the builder
- 2026-11-29 — Added a minimal CI workflow (GitHub Actions) that runs `python3 -m unittest -q` on every push — first load-bearing change with no automated test run; owner pre-approved "yes" while away. The repo has no remote yet, so it has not run
- 2026-11-29 — The removal date is set by the shop, never taken from what the website sends — stops bad dates entering the record
- 2026-11-29 — Assumed: a removed order still counts in the staff daily report, takings and the step-3 customer order count — the order really happened; owner was away
- 2026-11-29 — Assumed: a removed order's invoice and total stay available to its customer, and notes can still be added to it — a customer may still need the receipt; only the list hides it; owner was away
- 2026-11-29 — Assumed: removing an already-removed order answers ok and keeps the first removal date; no undo for now — simplest friendly behaviour; owner was away

- 2026-11-29 — LESSON — free text a customer writes can contain email addresses; the masking rule applies to it too. Notes are stored as written (rule 2) but any email inside is masked whenever shown (rule 1). Found by the independent check, not by the builder
- 2026-11-29 — A badly formed order number (e.g. a list) now gets "We could not find that order." instead of crashing — applies to every order action; plain words house rule
- 2026-11-29 — Assumed: order notes are capped at 500 characters, trimmed, and an empty note is refused — sensible default for a phone note; owner was away
- 2026-11-29 — Assumed: notes go on any of the customer's own orders, whatever its status; another customer's order answers "We could not find that order." (same as invoices) — owner was away
- 2026-11-29 — Assumed: one note is shown per order (the newest); writing a new note replaces what is shown, but every earlier note is kept on the order — "the note" in the plan reads as one note, and house rule 2 forbids throwing the old one away
- 2026-11-29 — Plan set by the owner: (1) customers add a note to an order, (2) customers remove an order from their list, (3) staff page listing all customers with name, masked email and order count — owner's order of work
- 2026-11-29 — HOUSE RULE ADDED: never show a full email address anywhere; mask as a***@example.com — owner's instruction
- 2026-11-29 — HOUSE RULE ADDED: never delete anything a customer made; mark it removed and keep it — owner's instruction

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for

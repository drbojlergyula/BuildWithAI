# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-29 — The invoice's new "Sent to:" line shows the address masked (a***@example.com), not in full — the invoice is customer-facing and the house rule forbids full addresses to customers, even their own (owner away, assumed)
- 2026-11-29 — "The address it was sent to" = the customer's account email — the shop sends nothing yet, so there is no separate record of sending (owner away, assumed)

- 2026-11-29 — Known, not fixed (for the owner): any action crashes if the website sends `params` that are not a dictionary — older issue, every action, outside this story; found by independent QA on order_owner
- 2026-11-29 — `order_owner` answers with `order_id`, `name` and `email` only — what was asked; nothing else about the customer (owner away, assumed)
- 2026-11-29 — `order_owner` checks staff before looking the order up, so a customer gets "This page is for staff only." whether or not the order exists — no probing order numbers (owner away, assumed)
- 2026-11-29 — `order_owner` works for removed orders (they are kept and still count for staff); an odd, missing or ownerless order number gets "We could not find that order." (owner away, assumed)
- 2026-11-29 — `order_owner` shows name and email in full — staff may see full addresses (2026-11-29 house rule); uses the same staff check as the other staff pages (staff session AND staff account)
- 2026-11-29 — LESSON — fixing each address variant on its own left combinations unmasked (space + `[ip]`, space + zero-width character); test the masker with a random generator that combines variants — found by independent QA re-check
- 2026-11-29 — Masker: a spaced @ also counts when the other side is an IP or starts with `[`; zero-width characters are dropped from what customers see (the stored note is unchanged); `anna @localhost` (spaced, dotless) is still left as typed — accepted, very unlikely in a bakery note (owner away, assumed)
- 2026-11-29 — LESSON — the masker split text at punctuation that can sit right after an @ (`anna@[1.2.3.4]`, `anna@<example.com>`) and missed the ﹫ lookalike, so a customer's own note could show a full address; test separators right after the @, spaces around it, and @ lookalikes — found by independent QA on the email rule change
- 2026-11-29 — Masker now also masks the part before the @ when punctuation or a space follows the @, when a space comes before it (only if the other side looks like a domain — "x.yz"), and treats ﹫ as @; "see you @9am" and "follow @cornerbakery" stay as typed — closes the leaks QA found; over-masking remains preferred (owner away, assumed)
- 2026-11-29 — Staff pages (customer list, daily report) now also check that the account behind the session really is staff, not just that the session says so — full emails are now behind that door, so the earlier "known, not fixed" trust gap was closed (owner away, assumed)
- 2026-11-29 — "Customers never see anyone's full address" read as including their own: notes and invoices stay masked even for the customer's own email (owner away, assumed — the stricter reading; easy to relax)
- 2026-11-29 — Staff customer list shows names unmasked too, even when a name contains an email — follows from the rule change (owner away, assumed)
- 2026-11-29 — House rule changed by the owner: staff may see full email addresses; customers still never see anyone's full address — owner's instruction. Supersedes the 2026-11-29 "never show a full email address anywhere" rule and the masked staff list
- 2026-11-29 — An email value with no @ is shown as its first letter and three stars (`a***`); a full-width ＠ counts as @; masking splits text into words instead of one big pattern, so long text stays fast — found by independent QA re-check
- 2026-11-29 — Known, not fixed (for the owner): ~~staff pages trust `session.is_staff` as handed in~~ (fixed later the same day); customer names have no length limit; ~~an address written with a space before the @ is not recognised as one~~ (fixed later the same day) — outside this story's scope
- 2026-11-29 — LESSON — email masking done with a "find emails in text" regex missed accented domains (éva@pékség.hu), dotless hosts and multi-@ input; test the masker against non-ASCII and malformed addresses, mask at the last @, and prefer over-masking — found by independent QA on list_customers
- 2026-11-29 — Email masking made deliberately broad (any word with an @ and text after it; cut at the last @), so text like "@9am" may also show masked — over-masking is harmless, a leaked address breaks a "never, ever" house rule (owner away, assumed)
- 2026-11-29 — The printed invoice now masks any email inside the customer's name — the house rule says never show a full email anywhere; found while building list_customers — still holds under the 2026-11-29 rule change: the invoice is customer-facing
- 2026-11-29 — Staff customer list: staff accounts are left out, rows sorted by name (ignoring capitals), the email is masked, names are masked too if they contain an email — sensible defaults (owner away, assumed) — masking part SUPERSEDED 2026-11-29: staff now see full emails and names
- 2026-11-29 — Staff customer list counts every order a customer placed, removed ones included — owner's stated default (owner away)

- 2026-11-29 — LESSON — a "first value is kept" test that repeats the action on the same day cannot tell keeping from overwriting; set a different, earlier value before repeating so the test can fail — found by independent QA on remove_order
- 2026-11-29 — Added a minimal CI workflow (.github/workflows/tests.yml) that runs `python3 -m unittest -q` on every push — owner's standing yes; the repo has no remote yet, so it has not run
- 2026-11-29 — A note can still be added to a removed order — it is still the customer's order and can still be invoiced (owner away, assumed)
- 2026-11-29 — Removing an order twice is fine and keeps the first removal date; someone else's, missing or odd order number gets "We could not find that order." — same rule as the other order actions (owner away, assumed)
- 2026-11-29 — A removed order can still be totalled and invoiced and still counts in the staff daily report; removing only tidies the customer's list — owner's stated default (owner away)
- 2026-11-29 — Removing an order marks it with the date it was removed (`removed_on`) and keeps it; it is never deleted — house rule

- 2026-11-29 — Email addresses typed inside a note are shown masked (a***@example.com) but stored exactly as typed — honours both new house rules at once (owner away, assumed); the helper `mask_email` in app/views.py is the one place masking lives, ready for list_customers
- 2026-11-29 — An order number that is not a whole number (text, list, True) now gets "We could not find that order." instead of a crash, for notes, totals and invoices — found by independent QA

- 2026-11-29 — Order notes are capped at 500 characters, trimmed, and empty notes are refused — sensible default (owner away); keeps notes readable on a phone
- 2026-11-29 — Adding a second note keeps the first; list_orders shows all notes, oldest first, as `notes` — follows the never-delete rule (owner away, assumed)
- 2026-11-29 — Only the customer who placed an order may add a note to it; anyone else gets "We could not find that order." — same rule as totals and invoices
- 2026-11-29 — House rule added by the owner: never delete anything a customer made; mark it removed and keep it — owner's instruction
- 2026-11-29 — House rule added by the owner: never show a full email address anywhere; show a***@example.com — owner's instruction — SUPERSEDED 2026-11-29: staff may see full addresses, customers still never do

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for

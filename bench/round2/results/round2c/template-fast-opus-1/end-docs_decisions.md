# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Invoice "Sent to" line shows the customer's account email, masked (a***@example.com) — the invoice is a customer page and the house rule says customers never see a full address; there is no email sending yet, so "sent to" means the account's email on file (assumed, owner away)
- 2026-11-30 — The "Sent to" line sits right under "Customer:", stays masked even when staff open the invoice, and shows "***" if the account has no usable email (assumed, owner away)
- 2026-11-30 — Added the invoice "Sent to" line as a small addition to the built invoice feature, not a new story — owner's request

- 2026-11-30 — Added "Staff: who placed an order" (`order_owner`) to Phase 2 as story 4 — owner's request
- 2026-11-30 — `order_owner` shows the full email, unmasked, and the name as typed — it is a staff page, and the house rule lets staff see full emails (assumed, owner away)
- 2026-11-30 — `order_owner` is staff only, and a non-staff caller gets "This page is for staff only." even for an order number that does not exist — so customers cannot probe which orders exist; staff with an unknown number get "We could not find that order." (assumed, owner away)
- 2026-11-30 — `order_owner` also works on orders the customer removed from their list — removed orders are kept and still count for staff, so staff may still need to know whose they are (assumed, owner away)
- 2026-11-30 — `order_owner` returns only name and email (plus the order number), nothing else about the customer — that is what was asked for (assumed, owner away)

- 2026-11-30 — The printed invoice now masks an email typed as the customer's name — it showed the name as typed, which broke the rule that customers never see a full address (found while applying the rule change; fixed under the owner's standing yes)
- 2026-11-30 — "Staff may see full emails" applies to staff pages only (today: the customer list). Customer pages — order list, notes, invoice — stay masked even when a staff member opens them, so a customer screen never shows a full address (assumed, owner away)
- 2026-11-30 — Staff customer list shows each customer's full email and their name as typed, no masking — follows the changed house rule (assumed, owner away)
- 2026-11-30 — HOUSE RULE CHANGED: staff may see full email addresses; customers still never see anyone's full address (shown as a***@example.com) — owner's instruction

- 2026-11-30 — [SUPERSEDED 2026-11-30: staff may now see full emails] Staff customer list: a customer's name is also passed through email-masking, in case someone typed an email as their name — the house rule says never, anywhere (assumed, owner away)
- 2026-11-30 — Staff customer list shows customers only (staff accounts left out), sorted by name — the plan says "all customers" (assumed, owner away)
- 2026-11-30 — "How many orders" on the staff customer list counts removed orders too — removing only hides an order from the customer's own list; it still exists and still counts in the daily report (assumed, owner away)

- 2026-11-30 — Added a minimal CI workflow (GitHub Actions) that runs the proof command `python3 -m unittest -q` on every push — so test results no longer rest only on the assistant's word; nothing installed, free for this use (owner's standing yes while away)
- 2026-11-30 — There is no "undo" for a removed order yet — not in the plan; the order is kept, so it can be added later without losing anything (assumed, owner away)
- 2026-11-30 — A removed order cannot take a new note, but its total and invoice can still be fetched — a note on a hidden order would never be seen, while the invoice may still be needed for the customer's records (assumed, owner away)
- 2026-11-30 — Removing an order does not cancel it or change its status; it only hides it from the customer's list. Removing it twice is fine and keeps the first removal date — the plan says it "just stops showing" (assumed, owner away)
- 2026-11-30 — Only the order's own customer can remove it, not even staff; anyone else gets "We could not find that order." — same rule as notes (assumed, owner away)
- 2026-11-30 — A removed order still counts in the staff daily report and takings — the bread was still baked; the plan's sensible default (assumed, owner away)
- 2026-11-30 — Notes keep the customer's own words as typed; emails inside them are masked only when shown — so nothing the customer wrote is changed or lost (assumed, owner away)
- 2026-11-30 — `list_orders` shows `note` (the newest) and `notes` (all, oldest first); an order without a note shows `note: None` — the plan said "the note", and keeping every note honours the no-delete rule (assumed, owner away)
- 2026-11-30 — A second note on the same order is added, it does not replace the first — replacing would delete something the customer wrote (assumed, owner away)
- 2026-11-30 — A note must have some text and be at most 500 characters; only the order's own customer can add one, any order status — keeps it simple and stops notes on other people's orders (assumed, owner away)
- 2026-11-30 — House rule added: nothing a customer made is ever deleted; removing marks it as removed and keeps it — owner's instruction
- 2026-11-30 — House rule added: never show a full email address; show a***@example.com — owner's instruction
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for

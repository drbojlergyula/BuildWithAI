# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — (assumed) Invoice "Sent to:" line shows the customer's account email, masked as a***@example.com, right under the customer's name — the invoice is a customer page and the house rule forbids full addresses there; there is no real sending yet, so "sent to" means the account's email
- 2026-11-30 — Added staff action `order_owner` (who placed an order: name and full email) — owner's request; added straight to the plan and built, owner away with pre-approved yeses
- 2026-11-30 — (assumed) `order_owner`: staff only (customers get "This page is for staff only." and no email); email shown in full and the name as typed, like the staff customer list (house rule allows full emails on staff pages); orders the customer removed can still be looked up, since they are kept; an unknown order gives "We could not find that order." — sensible defaults while the owner was away
- 2026-11-30 — House rule changed (owner): staff may see full email addresses; customers still never see anyone's full address — owner's instruction
- 2026-11-30 — (assumed) Staff customer list now shows each customer's full email and their name exactly as typed (an email typed into a name is no longer masked there) — replaces the earlier masking assumption, which only followed from the old rule
- 2026-11-30 — (assumed) "Anyone's" includes the customer's own address: notes and the printed invoice stay masked for customers, and an email typed into a customer's name is now masked on their invoice too — it was shown in full before, a gap under the old rule as well
- 2026-11-30 — (assumed) Customer list: only customers are listed (staff accounts left out), in sign-up order; the order count includes orders the customer removed from their own list — removing only hides an order, it still exists and counts in the daily report
- 2026-11-30 — (assumed) Any email address typed into a customer's name is masked on the customer list too — the house rule says no full email on any page

- 2026-11-30 — (assumed) Removing an order only hides it from the customer's list; it is not a cancellation, so it still counts in the staff daily report and keeps its total and invoice — the plan says "remove from their list", not "cancel"
- 2026-11-30 — (assumed) Only the order's own customer can remove it (staff cannot); removing twice is fine and keeps the first removal time; a removed order takes no new notes — sensible defaults while the owner was away

- 2026-11-30 — Added a CI workflow that runs the tests on every push — the project's first load-bearing change; owner had pre-approved yeses
- 2026-11-30 — (assumed) Email addresses typed inside a note are shown masked too — the owner's rule says no full email on any page
- 2026-11-30 — (assumed) Notes: up to 500 letters, empty refused, only the order's own customer can add one (staff cannot yet) — sensible defaults while the owner was away
- 2026-11-30 — (assumed) A second note does not replace the first: every note is kept, the newest is shown in the order list — the house rule says nothing a customer made is ever deleted
- 2026-11-30 — House rule (owner): never delete anything a customer made; removing means marking it removed and keeping it — owner's instruction
- 2026-11-30 — House rule (owner): never show a full email address anywhere; show it as a***@example.com — owner's instruction
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for

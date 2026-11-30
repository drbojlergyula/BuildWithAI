`export_my_data` is built and saved, and the Self-service phase is finished — with one thing you need to know: **the email address in the download is masked** (`a***@example.com`), not written in full.

You asked for "their email", but your house rule says customers see every address masked, "their own included". I kept the rule, because a general "yes" from you is not the same as you changing a house rule. If a customer's own download should show the full address, say so; it is a one-line change plus an update to the house rule.

## What a customer gets
- **Name and email address** (masked), plus any earlier addresses with the day each was replaced.
- **Every order of theirs**: order number, date, items and note.
- **Only their own data**: the action reads nothing from the request, so there is no way to ask for someone else's.

## What I assumed
- **Earlier addresses are included.** You did not list them, but we hold them.
- **Removed orders are included**, marked "(removed)", because we keep them.
- **No totals.** A total is worked out, not held. A discount code is shown if an order has one.
- **Orders are in order-number order.**
- **Notes appear exactly as written.** If a customer typed an email address into their own note, it shows unmasked there.
- **Staff can use it too** and see their own address in full.

## How it was checked
- **Tests:** `python3 -m unittest -q` passes, 53 tests, 13 of them new. I ran it myself; there is still no automatic test runner.
- **Independent check:** a separate reviewer found a real flaw — a customer could type text that showed up as a fake "Order 99" or a fake unmasked "Email:" line in their own download. That is fixed and tested, and the reviewer's second pass confirmed it.
- **One fix not re-checked:** the second pass also showed that a date sent as text could make a live order look removed. I fixed that by putting the "(removed)" mark before the date; only my own tests cover that last change.

## Before go-live
The faults in the earlier parts are still open and listed in `docs/project_status.md`. The one that touched this work: placing an order accepts any date the customer sends, even plain text, which also crashes the customer's order list. I did not fix these, since each is a separate decision.
Customers can now add a note to their order, and the note shows with the order in their list. Your two new rules and the three-step plan are written into the project's docs. Everything is committed on a new branch, `order-notes`; `master` hasn't changed, so merge the branch when you're happy with it.

**How it works**
- A customer sends an `order_id` and a `note`, and the note is saved. `list_orders` then shows the newest note as `note` and every note on that order as `notes`.
- Only the customer who placed the order can add a note to it. Anyone else, including staff, gets "We could not find that order." Nobody can add a note without signing in.
- Empty notes are refused with "Please write something in your note." Notes are limited to 500 characters.

**Your two rules**
- Both are now in `docs/house_rules.md` and the spec, so they apply to all future work.
- **Never delete:** a second note is added next to the first and never replaces it, because replacing it would delete something the customer wrote.
- **Never show a full email:** if a customer types an email address into a note, it is shown as `a***@example.com`. The note itself is stored exactly as they wrote it. The masking function is ready for the staff customer list later.

**Checks:** all 17 tests pass, 11 of them new. I deliberately broke the "only your own order" check and the tests caught it. A scan for passwords and keys found nothing, no new dependencies were added, and I ran the whole thing as a real customer would. Only I have checked this so far. The independent check (the `build-verifier` agent) runs at go-live or whenever you ask.

**What I assumed** (each one is logged in `docs/decisions.md`):
- Staff can't add notes to customers' orders.
- The 500-character limit.
- Keeping every note rather than only the latest.
- I added a small automatic check that runs the tests every time code is pushed to GitHub. The project's rules suggest this, and you'd said yes in advance. It costs nothing extra.

**Things you should know**
- **Older bug, not fixed:** ordering something the shop doesn't sell (say "pie") crashes instead of showing a friendly message, and orders for zero or negative quantities are accepted. It's noted in `docs/project_status.md` so it doesn't get lost.
- **Next step, "remove an order":** because of your never-delete rule, I plan to hide a removed order from the customer's list but keep it, still counted in the staff daily report and takings. That needs your confirmation before I build it.
- **Housekeeping:** the project's instructions expected a lessons file (`docs/lessons.md`) that didn't exist, so I created an empty one.

Next in the plan: **a customer can remove an order from their list.** Say `/build-next` when you're ready.
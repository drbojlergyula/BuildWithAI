The staff page is built: `customer_orders` takes `account_id` and returns the customer's `name`, their full `email` and their `orders`. All 33 tests pass (`python3 -m unittest -q`, run by me on this machine), and it is committed on the `feature/reorder` branch, where the previous two items live.

An independent check by the build-verifier found one real fault: an order saved with a badly formed date crashed the page. That is fixed and tested, but the fix was not sent back for a second independent check.

Each order row has its number, date, items, total, status and note, oldest first. Totals are rounded half up, so one roll shows 191 Ft here, while the customer's own order list still shows 190 Ft (the known problem waiting for you).

What I assumed while you were away, all written in `docs/decisions.md` and listed in `docs/project_status.md` for you to overrule:

- **Staff only:** a customer gets "This page is for staff only." whatever number they type, so they learn nothing about anyone. The page checks both the staff sign-in and that the account really is a staff account, which is stricter than the three older staff pages.
- **Removed orders are shown to staff**, marked "removed". The customer's own list still hides them.
- **Notes are shown to staff.** A note is whatever the customer typed, so the website must show it as plain text when the pages are built.
- **Current email address only.** The earlier addresses kept on the account are not shown.
- **Staff accounts are not customers.** Asking for one answers "We could not find that customer.", the same as a number that does not exist.
- **An order that cannot be priced shows no total** rather than a wrong one or a crash. `place_order` still accepts things we do not sell and nonsense quantities; I left that alone, as before.

Next in the plan is `export_my_data`, the last item before going live.
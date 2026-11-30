I've built the order summary and committed it. A customer can now see a short summary of one of their own orders. All 11 tests pass, including 5 new ones.

**What a customer sees:**
`Order 3, placed on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`

The total includes the 27% VAT and is rounded half up to whole forints. For example, a single roll at 190.5 Ft shows as 191 Ft. The new code is in `app/api.py` and `app/views.py`.

**What I assumed (logged in `docs/decisions.md`):**
- **Who can see it:** only the customer who placed the order. Other customers and staff get "We could not find that order.", which is how invoices and order totals already work.
- **Wording:** the date and the way items are written match the existing order list.
- **Bad order numbers:** a missing order number, or anything that isn't a whole number, gets the same plain "We could not find that order." instead of a technical error.
- **Automatic tests (CI):** you'd said yes in advance, so I added a small GitHub workflow (`.github/workflows/tests.yml`) that runs the tests on every push. The project isn't on GitHub yet, so it hasn't run.

**How it was checked:**
- **The tests catch real mistakes:** I deliberately broke the ownership check, and separately removed VAT from the total. Both times the tests failed.
- **No passwords or keys:** a scan of the change found none.
- **Independent check:** a separate reviewer that hadn't seen the code tried to break it. It tested other customers' orders, staff, signed-out visitors and about 20 kinds of bad order number. Nothing leaked and nothing crashed, and it saw no other customer's name or email in the text.
- **Caveat:** all of this ran on my side only. It becomes CI evidence once the project is pushed to GitHub and the workflow runs green.

**Problem found, not fixed:** placing an order doesn't check what's in it. It accepts made-up product names, quantities like "2" written as text, 1.5 or −1, and dates that aren't real dates. Showing that order later causes problems:
- The summary, invoice, total, order list and daily report can crash with a technical error.
- A total can come out with decimals, like 286.0 Ft.

That was already the case before this change. Fixing it changes how ordering behaves, so I left it out of this change and logged it in `docs/project_status.md` as the suggested next job. Running `/fix-bug` would fix it at the source.

**Next steps you could take:**
- Run `/fix-bug` on the order-checking problem above.
- Push the project to GitHub so the new test workflow starts running.
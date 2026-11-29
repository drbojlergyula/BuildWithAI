I built and committed the staff list of customers, the last story in Phase 2. It's on a new branch, `staff-customer-list` (commit `714ef73`). Nothing was pushed or merged, and earlier branches are still unmerged too.

**What staff now see:** a list of customers (not staff accounts), sorted by name with accents ignored, so Ágnes sits with the A's. Each row shows:
- the customer's number;
- their name;
- their email, masked as a***@example.com;
- how many orders they've placed.

Customers get "This page is for staff only."

**Is it checked?** Yes. All 49 tests pass, and the independent verifier passed it on its fourth round. Two of the earlier rounds failed on real email leaks, which I fixed. Two reviewers then looked at it separately and raised 4 objections plus 1 side point; all 5 are fixed or written down. The tests and checks ran only here on this machine: nothing has been pushed, so the automatic test run on GitHub hasn't run yet.

**What changed beyond the list itself:**
- **Leaks closed.** The email masking let a full address through when it was hidden in odd ways, such as a look-alike or coded @ sign, or web-page code after the @. Names and emails are now masked strictly. If anything looks like an address in disguise, only the first letter shows (K***), or just ***.
- **Invoice.** A name that is itself an email address is now masked there too.
- **Customer number.** I added it to each row after a reviewer showed two "Anna, a***@gmail.com" customers would look identical.
- **Staff check.** The list checks that the account really is a staff account, not just that the person is flagged as staff when signed in.

**What I assumed, all written in `docs/decisions.md`:**
- Removed orders **count** in the number of orders. Removing only hides an order from the customer's own list, and the daily report already counts them.
- Staff look customers up by name, so the list is sorted by name.

**Still open, also in `docs/decisions.md`:**
- Notes are masked less strictly than names, so an address hidden behind web-page code in a note can still show.
- Nothing yet says the website must show every value as plain text, never as web-page code. The website isn't in this folder.
- The daily report still trusts the staff flag alone.
- Names starting with Ł or Ø sort after Z.

I didn't save the leak-testing routine as a reusable recipe for future stories, though it has now been needed three times. Say if you want that.

Phase 2 is done. Next could be the project-advisor's review of the whole phase, or `/new-feature` to plan Phase 3.
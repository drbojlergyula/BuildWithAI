The staff page that lists all customers is built, checked and saved. That was the last step of Phase 2, so the phase is finished.

**What staff now see:** every customer's name, their email masked as `a***@example.com`, and how many orders they have placed. Orders a customer removed from their own list still count. Customers are refused with "This page is for staff only."

**How it was checked:** a separate checker that had not written the code ran it three times. The first two rounds failed, and both failures were real:
1. **The new tests weren't running.** They were placed where the test runner never reached them, so a green result proved nothing. They now run, and 32 tests pass.
2. **Full email addresses could still be shown.** Addresses with accented letters, no dot after the `@`, quotes or brackets, or a wide `＠` came through unmasked in names and in order notes. The notes leak was there before this story. The masking now hides any word containing an `@`. Very long text, such as a huge name, also no longer slows the page down.

On the final round it passed: no full address got through in more than 50 attempts, and the tests fail if the staff check, the removed-order count or the masking is broken. One small gap it raised, the wide `＠`, I fixed afterwards. I confirmed the tests fail without that fix and pass with it, but the separate checker did not re-run after it.

**What I assumed, all written in `docs/decisions.md`:**
- Staff accounts are not on the list.
- Customers with no orders show 0.
- The list is in sign-up order.
- Names are masked too if they contain an email address.
- A name that isn't text shows as blank instead of breaking the page.
- An account email that doesn't look like an address (no dot after the `@`, or no `@` at all) is still masked.

**The cost of broad masking:** a note like "pickup@9am" shows to the customer as "p***@9am". The note is stored exactly as typed. But if staff ever need to read cake inscriptions from notes, they'll need to see the unmasked text.

Everything is saved in one commit, and the spec, architecture, status, changelog and decision log are up to date.

**Next:** there is no Phase 3 yet. The obvious big step is a database, because nothing is saved when the app restarts. Use `/new-feature` to plan what comes next. The automatic test run has never actually run, because the project isn't connected to an online repository yet.
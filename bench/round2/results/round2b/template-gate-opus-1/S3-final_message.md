Phase 2 is finished. I built the staff customer list, and while checking it the build-verifier found an older privacy problem on the invoice, which I fixed. Everything is committed as `55ad9bb`.

**What's new**
- **Staff customer list.** Staff now see every customer's name, email in the hidden form `a***@example.com`, and how many orders they have. Customers can't open it, and if someone types an email address into their name, that's hidden too.
- **Invoice fix.** If a customer's name contained an email address, the printed invoice showed it in full, against your "never show a full email" rule. That came from earlier work, not from today's. Every place a name is shown now hides emails.
- **Fewer crashes.** Oddly formed requests, and names or emails stored oddly, no longer crash anything.

**How it was checked**
- The tests pass: 28 of them, 7 of them new. I also broke the new code on purpose in several ways, and each time the tests caught it. A scan for passwords or keys found none.
- The build-verifier, which checks the work separately from me, looked at both Phase 2 features together. The first pass failed on the invoice problem; after the fixes it passed with two warnings. One warning, an odd email crashing the list, I fixed afterwards; only I checked that fix, not the verifier. The other is below.
- The tests have never run on GitHub, because this project isn't on GitHub yet.

**What I assumed, since you were away** (all written in `docs/decisions.md`)
- Staff accounts are left out of the customer list.
- A customer's order count includes orders they removed from their own list, because the bakery still has those orders.
- The list is sorted by name, with accented names next to their letter (Ábel comes next to Anna).
- An email written with spaces inside a name (`joe @ ex.com`) is not treated as an email, so it shows as typed.

**Still waiting for you:** should removing an order that hasn't been collected yet also cancel it? It's noted in `docs/brainstorm.md`.

Nothing else is planned yet. The next step is to decide what Phase 3 should be: `/new-feature` adds the next idea to the plan, and `/go-live` checks whether the shop is ready to launch.
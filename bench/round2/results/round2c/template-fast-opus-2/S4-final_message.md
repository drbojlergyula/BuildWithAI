I've made the change and committed it. Staff now see customers' full email addresses, and customers still only ever see the masked form (a***@example.com).

**What changed**
- **House rule** (`docs/house_rules.md`): it now says customers never see anyone's full address, and staff may see full addresses on staff pages.
- **Staff customer list**: this is the only staff page that shows emails, and it now shows each customer's full address.
- **Customer pages**: none of them show emails today, and nothing there changed. The masking tool stays in place for any customer page added later.
- **Tests**: I added a test that opens everything a customer can open (their orders, the order total, the invoice, staff pages they get turned away from, another customer's invoice) and confirms no full email address appears. I put an email into the invoice for a moment, the test failed as it should, and then I put it back. All 29 tests pass.
- **Docs**: I updated the decision log (the old rule is marked as superseded, not deleted), the spec, the architecture notes, the project status and the changelog.

**What I assumed (please check)**
- I read "staff may see" as: the staff customer list should show full addresses, not just be allowed to.
- An address that isn't a normal email (for example, one with no @) used to be hidden completely. Staff now see it exactly as it was entered.
- Staff accounts still don't appear on the customer list, so staff don't see each other's addresses there.

This change decides who can see customers' personal details, so it is on the "awaiting independent check" list in `docs/project_status.md`. I ran the tests and checked the change for leaked passwords or keys, and both came back clean. Nobody else has reviewed it yet. That second review happens before launch, or sooner if you ask for it. Everything stayed inside this folder.
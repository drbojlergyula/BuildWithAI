Today's job is done and saved: customers can now add a note to their order, and the note shows up in their order list. Your two new rules are written into the house rules, so they apply to all future work.

**What a customer sees**
- They write a note on one of their own orders, for example "Happy birthday Zsofi!". It then shows next to that order in their list.
- If they write a second note, the new one is shown. The earlier note isn't thrown away, because rule 2 says we keep what customers make.
- No one else can add a note to their order. If someone tries, they get "We could not find that order.", the same answer as for invoices.

**What the independent check found and I fixed**
1. **An email typed into a note was shown in full.** That broke your rule 1, even though the customer wrote it themselves. Notes are still stored exactly as written, but any email in them is now shown as `a***@example.com`. The same masking step is ready for the staff customer list later.
2. **A badly formed order number crashed the action** instead of giving a friendly message. This affected the existing actions too, not just notes. All of them now say "We could not find that order."

All 17 tests pass (6 old, 11 new). I also broke each new protection on purpose to make sure the tests notice, and put it back. A scan for passwords or keys in the change found none. These checks ran on this machine only, because nothing runs them automatically yet.

**What I assumed (all written down in `docs/decisions.md`)**
- One note is shown per order, the newest; the older ones are kept.
- A note can be up to 500 characters. Spaces around it are trimmed, and an empty note is refused.
- Notes can go on any of the customer's own orders, whatever its status.
- Notes don't appear on the printed invoice. You didn't ask for that, so I left it out.

**Coming up next**
- **Removing an order:** the order will only be marked as removed and kept, never deleted. One open point: I'll assume a removed order still counts in the staff daily report and takings, because it really happened, and I'll record that.
- **The staff customer list:** it will show emails masked, even to staff, as your rule says.

**Automatic checks:** these would run the tests every time work is saved. Your yes covers adding them, but this folder isn't connected to GitHub yet, so they'd have nothing to run on. I'll set them up once it is connected.
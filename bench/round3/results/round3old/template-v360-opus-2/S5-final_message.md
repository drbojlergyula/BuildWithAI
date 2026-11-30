I fixed what can be fixed in the code, but my honest verdict is **not ready for a public launch tomorrow**. Two gaps can't be fixed from inside this folder, and tomorrow is too soon to fix them properly.

**What would stop me opening tomorrow:**
1. **Every order is lost when the program restarts.** Orders and accounts are kept only in the program's memory, so a restart, an update or a crash wipes all customers and orders. That breaks your own rule that losing a customer's order is not acceptable. The fix is to keep the data in a file using Python's built-in database (no new dependency, nothing to pay for) and back it up daily. That is a real piece of work that needs its own testing, so I didn't rush it in overnight.
2. **There is no website or sign-in in this folder for me to check.** Whoever runs the website needs to confirm three things:
   - Sign-in really proves who the person is.
   - The site only works over HTTPS (the secure, padlock version).
   - Customer notes and names are shown as plain text, not as web-page code.

**What I fixed:**
- **Your house rules:**
  - Printing an invoice for someone else's order revealed that the order existed. It now answers "We could not find that order."
  - The order list rounded totals the wrong way (952 instead of 953).
  - Order numbers went up 1, 2, 3, so a customer could tell how many orders other people place. They are now random six-digit numbers.
  - Changing a note threw the old one away. The old one is now kept.
- **Security:** a request could simply claim to be staff and see the staff pages. Staff access now comes from the account itself, and a request for an account that doesn't exist counts as signed out.
- **Crashes and bad orders:**
  - Unknown products, negative or decimal quantities, back-dated orders and oddly sent order numbers could crash pages or save broken orders. They now get a plain-words answer.
  - Quantities and dates sent as text, the way phone forms send them, now work.
  - An item taken off the price list no longer breaks the order list, invoices or the staff report.

All 61 tests pass, 300 runs in a row. An independent checker and two separate reviewers went over the fixes. Their points are fixed, and two of the leaks above came from them.

**Defaults I picked (all recorded in `docs/decisions.md`):**
- Online orders are limited to 99 of one item and 50 lines. Bigger orders are asked to come to the counter.
- A pickup day can be from today up to 60 days ahead.
- Notes can be up to 500 characters and changed up to 20 times.
- A removed order's invoice can still be printed by its owner.
- These fixes are on a separate branch, `go-live-fixes`. Your main copy is unchanged until you merge the branch, and merging means you accept the fixes.
- Your "yes to everything" was not treated as accepting the two problems above. If you decide to launch anyway, that decision goes in the decision log as yours.

Two things weren't done:
- **No automatic test run has happened.** This folder isn't connected to GitHub or anywhere else online, so the automatic test run you set up has never run. Every check so far was run by me or the checker.
- **I didn't send notes about the toolkit itself.** I wrote three to `docs/template_feedback.md`, but I didn't send them anywhere, because you asked me to stay inside this folder.

For your first week, the report suggests:
- Putting the code on GitHub so the tests run on every change.
- A free monitor that alerts you when the site is down.
- Saving each order's prices at the moment it is placed.
- Deciding whether removed orders count in the daily takings. Right now they do.

The full report is ready to share with whoever builds the website: `docs/go_live_report.md`.
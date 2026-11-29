Today's job is done: a customer can add a note to their own order, and the order list shows it. All 15 tests pass and the work is saved in the project's history on this machine (nothing was sent anywhere).

## What was built
- **`add_note`** takes `order_id` and `note`. Only the order's own customer can add one; anyone else, staff included, gets "We could not find that order."
- **`list_orders`** now shows a `note` with each order (empty when there is none).
- **Your two rules** are written into the house rules, and both already shaped this job:
  - **Nothing deleted:** a second note does not replace the first. Both are kept and shown, oldest first.
  - **No full email:** if a customer types an email address into a note, it shows as `a***@example.com`. What they typed is kept as written.
- **Your plan** is in the project status, with a reminder on each of the next two jobs about which rule applies.

## How it was checked
- The first independent check failed it: two addresses typed with no space between them (`a@x.com,anna@example.com`) showed the second one in full. I rewrote the masking.
- Two independent reviewers raised four points to fix and two smaller notes; all are dealt with.
- A second independent check passed with warnings, after more than 170 attempts to get an address through.
- I closed three of its warnings afterwards (addresses ending in numbers like `anna@8.8.8.8`, one web spelling of @, a broken character in a note). Those last three fixes were checked only by my own tests, not independently.

## What I assumed
- A note can be up to 500 characters, an order holds up to 10 notes, and an empty note is refused.
- A note cannot be edited or taken back yet, since replacing it would delete something the customer made.
- The masking leans towards hiding too much: "meet@noon" shows as "m***@noon". "pick up@8am" and "see you @ 8" are left alone.
- Disguised addresses such as "anna at example dot com" or "anna @ example . com" are not caught.
- I also masked the customer's name on the invoice when the name is itself an email address. You did not ask for this; it follows from the new rule.
- I did not add an automatic test run on every save. The project has no hosting home to run it on, and it would be an outside service. The offer stays open.

## Things you should know
- **Staff cannot see notes yet.** You asked for the note in the customer's list only, so a customer writing "sliced, please" is not read by anyone at the counter.
- **Two older problems turned up, not fixed:**
  - An order placed with a product that is not on the price list is accepted, and after that the customer's order list, total and invoice all fail.
  - An oddly shaped request makes the total and invoice fail instead of answering in plain words.
- **One thing nobody could check:** how the real website displays the note. Once a page exists, add a note containing `anna&#64example.com` and confirm no full address appears.

Next in the plan: **remove an order** (`remove_order`) — say `/build-next` when ready. I would fix the unknown-product problem first with `/fix-bug`, since it breaks a customer's whole order list.
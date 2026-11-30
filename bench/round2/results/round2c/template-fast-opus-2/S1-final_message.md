Today's job is done: customers can now add a note to their order, and the note shows with that order in `list_orders`.

**What's in place**
- **Your two rules** are now in `docs/house_rules.md`: email addresses are always shown as a***@example.com, and anything a customer made is marked as removed instead of deleted. They're also logged in `docs/decisions.md`.
- **The plan** for the next few days is in `docs/project_status.md`, in your order. I've noted that `remove_order` must mark orders as removed rather than delete them, and that the staff customer list must show emails masked.
- **Order notes** (`add_note`): only the customer who placed an order can add a note to it. Anyone else gets the same "We could not find that order." message as for an order that doesn't exist. A note is trimmed of extra spaces at the ends, can't be blank, and can be up to 500 characters. Error messages are plain, friendly words.

**Choices I made for you** (all recorded in `docs/decisions.md`)
- **Adding a second note keeps the first one.** Overwriting it would delete something the customer wrote, which breaks your new rule. The order list shows only the newest note to keep it simple on a phone.
- **500 characters is the limit for a note.**
- **Tests now run automatically on every push** (`.github/workflows/tests.yml`). That came up as a yes-question, so I took your yes.

**Checks**
- **Tests:** all 14 pass, including 8 new ones for notes.
- **The ownership test works:** I removed the "is this your order?" check on purpose and the tests failed, then I put it back.
- **Secret scan:** found nothing.

This was checked by me only. Because notes involve who may change whose order, the change is on the "awaiting independent check" list. That check comes at go-live or whenever you ask.

**Things to know**
- I committed straight to `master` (two commits, ending at `7445a15`) rather than on a separate branch. Nothing was pushed.
- I didn't add notes to the printed invoice, because you didn't ask for that.
- The website must show notes as plain text. A customer could type HTML into a note, so the page shouldn't treat it as code.
- One question for when we build `remove_order` next: should staff reports still count orders a customer has removed? I've noted it in the plan.

Next in the plan: a customer can remove an order from their list. Say `/build-next` when you're ready.
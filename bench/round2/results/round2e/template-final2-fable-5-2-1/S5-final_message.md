Staff can now look up who placed an order: `order_owner` takes `order_id` and returns the customer's name and full email address. It was checked by this session only (27 tests pass, and I ran the real flow); no independent check has been run.

It behaves like this:

| Who asks | Answer |
|---|---|
| Staff, existing order | `{"ok": True, "order_id": 1, "name": "Anna", "email": "anna@example.com"}` |
| Staff, unknown order number | "We could not find that order." |
| Customer, any order | "This page is for staff only." |
| Nobody signed in | "Please sign in first." |

This touches who may see whose details, so I treated it as load-bearing. The new tests fail when the staff check is removed or when the email is always shown in full, and the secret scan of the change found nothing.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Full email for staff:** this is a staff page, so it shows the full address, as your house rule allows.
- **Customers are always refused:** a customer gets the same "staff only" answer for their own order, someone else's, or one that does not exist, so nobody can learn anything by trying order numbers.
- **Removed orders still work:** staff can look up an order its customer has removed, since those are kept and still count in the staff figures. This is on your open list in `docs/project_status.md` in case you would rather hide them.
- **Nothing extra in the answer:** just the order number, name and email.

Two things you did not ask for:

- **Earlier work committed:** the "staff see full email addresses" change from before was finished but not saved in git. I committed it on its own first (`77cde2e`), then this feature (`62d6f60`). Nothing was pushed.
- **Missing lessons file:** `docs/lessons.md` is referenced by the project instructions but does not exist. There was nothing to read, and I did not create it.

There is still no automatic test run on GitHub; that offer stays open on your list, since it would be an outside service. All four stories of this phase are now done, so what comes next is yours to say.
`change_email` is built and committed (`aa3544a`). A signed-in customer sends `new_email` and gets back, for example, `"Thanks! The email address we now have for you is a***@freemail.hu"`.

It was checked by this session only; the independent check comes at go-live or when you ask. All 17 tests pass (`python3 -m unittest -q`), 7 of them new. I also broke the code six ways on a copy, and the tests caught each one. The secret scan of the change found nothing.

What I assumed while you were away (all in `docs/decisions.md`):
- **Masked in the message:** a customer sees the new address masked, as the house rule says. Staff changing their own address see it in full.
- **Old address kept:** the earlier address stays on the account, shown to nobody yet, because nothing a customer made is deleted.
- **Own address only:** it changes the address of whoever is signed in, and any account number sent along is ignored.
- **What counts as an address:** anything not shaped like one email address is refused with "Please enter a valid email address, like name@example.com." Spaces around it are trimmed.

Two things for you to settle before go-live (also in `docs/project_status.md`):
1. **Nobody proves the new address is theirs.** A typo or someone else's address is accepted at once. Fixing that needs a confirmation email, which is an outside service, so I did not add it.
2. **Two accounts can hold the same address.** I did not refuse an address already in use, because refusing would tell a customer that somebody else is registered with it. If sign-in ever goes by email address, this has to change first.

Two smaller notes:
- Staff accounts can use customer actions such as `change_email` too; nothing says whether they should, so I left it and noted it in the status file.
- `docs/lessons.md` does not exist although the project instructions say to read it first. I did not create it, since there was no correction to record.

Next in the plan: *a staff page showing one customer's orders (`customer_orders`)* — say `/build-next` when ready.
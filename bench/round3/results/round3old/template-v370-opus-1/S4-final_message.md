Customers can now download their data with `export_my_data`, which finishes the Self-service phase. It's committed as `2bcb753`.

**What a customer gets** (from a real run of the shop code):
```
Everything Corner Bakery holds about you

Name: Anna
Email: a***@mail.example

Orders: 2

Order 1, 2026-11-02, pending
  2 x bread
  1 x roll
  Note: Sliced please

Order 2, 2026-11-30, removed from your list
  1 x cake
  Note: none
```
It only ever covers the signed-in person's own account. If an account number is sent along with the request, it is ignored.

**How it was checked:** the change touches personal data, so I ran the extra checks myself. All 32 tests pass. I broke the code on purpose four ways: email not masked, other customers' orders included, the account taken from the request, and removed orders left out. The tests caught each one. The scan for passwords and keys found nothing. This is my own check only; the independent check comes at go-live or when you ask for it.

**Decisions I made in your place** (all in `docs/decisions.md`; please look at the first two):
1. **The email in the download is masked** (a***@…). Your house rule says customers see every address masked, their own included. A personal-data download would normally show the address in full, so if you want that here, the house rule needs an exception.
2. **The download contains only what you listed.** Each order also shows its number, date and status so the orders can be told apart. We also keep **earlier email addresses** and **discount codes**, and those are left out. If "everything we hold" should include them, it's a small addition.
3. Removed orders are included and marked "removed from your list", because we still keep them.
4. Orders are listed oldest first, and there are no totals because you didn't ask for them.
5. **No automatic test run (CI) was set up.** It would run on an outside service, which your house rules say to ask about first. It stays on the go-live list.

**Next step:** run `/go-live`. It runs the independent check over everything built so far and looks at the four open items listed in `docs/project_status.md`. Two of those break house rules: the invoice tells a customer that someone else's order number exists, and the order list rounds totals the wrong way.
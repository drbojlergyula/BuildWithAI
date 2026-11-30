`export_my_data` is built and committed, and all four items of the Self-service phase are now done. It was checked by this session only: all 35 tests pass, the 7 new tests each fail when I deliberately break the code, and the secret scan of the change is clean. The independent check comes at go-live or when you ask.

A customer's download looks like this:

```
Everything we hold about you

Name: Kovács Anna
Email: a***@example.com

Your orders:

Order 1, placed on 2026-11-30
  2 x bread
  1 x roll
  Note: for Saturday

Order 2, placed on 2026-11-30 (you removed this order from your list)
  1 x cake
  Note: none
```

It is always the signed-in person's own data; whatever account or order number the website sends is ignored.

## What I assumed

All of these are in `docs/decisions.md`, marked for you to confirm:

- **The email is masked.** Your house rule says customers see every address masked, their own included, so the download shows `a***@example.com`. If a download of "everything we hold" should show the full address, the house rule needs changing — that is your call.
- **Removed orders are included**, marked as removed. We still hold them, and you asked for everything we hold.
- **Only what you listed is in it**, plus each order's number and date. Earlier email addresses, discount codes and totals are left out. Without totals, an order with something not on the price list still downloads.
- **Staff can download their own data too**, with their own address in full. Nobody can download anyone else's.
- **The action returns plain text.** Turning it into a file to save is the website's job.

## Before go-live

- **Known problems:** the three in `docs/project_status.md` are still open and untouched — the unpriced-product crash, the invoice message that reveals an order number exists, and the older staff pages trusting the session's staff flag alone.
- **Tests on GitHub:** the project still has no GitHub address, so the automatic test run has never run.

Next in the plan: go live — say `/go-live` when ready. It will run the independent check over everything waiting for one.
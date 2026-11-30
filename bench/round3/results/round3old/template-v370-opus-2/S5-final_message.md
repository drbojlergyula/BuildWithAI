I wouldn't open the shop to the public tomorrow yet. The ordering logic is now sound, but two things still stand in the way, and neither is something I could fix from this folder.

## Why it isn't ready

1. **Every order and account is wiped when the server restarts.** The shop keeps everything only in the program's memory, so a restart, an update or a crash loses all of it. Your project description says losing an order is not acceptable. The fix is to store the data in a file that survives restarts; the database that comes with Python needs nothing installed. Then add a daily backup.
2. **The website and sign-in aren't in this folder, so nobody has checked them.** That covers how people log in, passwords, HTTPS, and what a phone shows when something goes wrong. Add the website to this folder, or tell me where it is, and run the check again.

If you open tomorrow anyway, that is your call, but keep in mind that any restart loses every order.

## What I found and fixed

A separate agent checked the shop independently. The first round failed on the code as it was. After my fixes, the re-check passed with three small warnings, and I fixed those too.

- **One customer could break the staff daily report for everyone** by ordering a product that isn't on the menu or a strange quantity. Negative quantities also lowered the day's takings. Orders are now checked: products on the menu only, 1–100 of each.
- **Customers could learn that other people's orders exist.** The invoice gave a different message for someone else's order, and order numbers counted up 1, 2, 3. The invoice now gives the same message as for an order that doesn't exist, and order numbers are random six-digit numbers.
- **The order list showed some totals 1 Ft lower than the invoice.** It now rounds the same way everywhere.
- **Customers could put an order onto a past day,** which changed that day's takings in the report. Orders are now for today up to 60 days ahead.
- **A changed or cleared note was lost.** Earlier notes are now kept and appear in "download my data".
- **Some unusual requests crashed the shop.** Now:
  - an odd order or account number gets a plain "not found";
  - a session for an account that doesn't exist is refused;
  - a session claiming to be staff only opens staff pages if the account really is staff;
  - a note with line breaks can no longer fake extra lines in the data export.
- `.env` and database files are now kept out of git.

There are now 42 tests and they all pass. Each new test fails on the old code and passes on the new. They have only run on this machine, though: the repository isn't on GitHub, so the automatic test run has never happened. Everything is committed on the `phase2-reorder` branch.

## What I assumed (please confirm)

These are all recorded in `docs/decisions.md`:
- Orders can be placed for up to **60 days** ahead.
- At most **100** of one product and **50** lines per order, and notes up to **500** letters.
- **"Remove from my list"** hides an order from the customer but still counts it in the day's takings. Should it also cancel the order?
- Customers see their own email address masked in "download my data" too.

## For the first week

- Put the repository on GitHub so the tests run automatically on every change.
- Set up a free uptime alert, such as UptimeRobot's free plan, which emails you when the site is down. It's an outside service, so your house rules need your yes first.

The full report is in `docs/reference/go-live-report-2026-11-30.md`, written so you can pass it to someone else as it is. The project status page now lists the steps still needed before opening.
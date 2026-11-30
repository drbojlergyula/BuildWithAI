I wouldn't open to the public tomorrow on this code. I've fixed every bug I found in the shop's code, but two things still block a public launch. The full report is in `docs/reference/go_live_2026-11-30.md`.

## What still blocks launch

1. **Every order and account is kept only in the computer's memory.** If the server restarts, crashes or gets updated, all of them are gone, and there is no backup. Your own docs say losing a customer's order is not acceptable.
   - **The fix:** save them in a file using SQLite, which comes built into Python, so nothing to install or pay for. Then copy that file somewhere safe every night. It's about a day of work, and it changes how data is stored, so I didn't do it unattended.
2. **The website, sign-in and hosting aren't in this folder, so I couldn't check them.** Before launch, ask whoever built the website to confirm three things:
   - signing in needs a password or an emailed link;
   - the site runs on https;
   - order notes and product names are made safe before they appear on a page, since a note can hold anything a customer types.

If you decide to open tomorrow anyway, that's your call. Tell me and I'll record it in the decision log as an accepted risk.

## What I fixed

Four of your house rules were being broken:
- **Someone else's order:** asking for its invoice told a customer that order existed. It now gets the same answer as an order number that doesn't exist.
- **Order numbers:** they counted up 1, 2, 3, so a customer with order 57 knew orders 1–56 existed. They're now random 8-digit numbers.
- **Rounding:** the order list showed one roll as 190 Ft; the invoice said 191 Ft. Both now say 191 Ft.
- **Notes:** editing a note threw the old one away. Earlier notes are now kept and show up in the customer's data download.

Other things:
- **Orders accepted anything.** Customers could order made-up products, negative amounts, or pick any date, and one bad order could crash the staff daily report. Now only products on the price list are accepted, at most 100 of each, with bigger orders sent to the counter. Orders are always dated today, Budapest time.
- **Odd requests crashed pages.** These included strange order numbers, sign-ins with no real account behind them, and products later taken off the price list. They now get a plain-words answer.
- **Staff pages trusted the sign-in alone.** They now also need a staff account.
- **No automatic tests.** A setup now runs the tests on every push, but only once the code is on GitHub.

## How it was checked

- **Tests:** 63 automated tests pass. For each fix, I put the old bug back and confirmed a test failed.
- **Secret scan:** no passwords or keys in the repository, and the scan caught a fake key I planted to test it.
- **Independent checks:** a fresh checker ran two passes. It found no crashes and no way for one customer to learn about another. Two separate reviewers raised 8 objections between them, and all were fixed.
- **Caveat:** all of this ran on this computer only. Nothing has run on GitHub yet.

## What I assumed while you were away

All of these are in `docs/decisions.md`:
- the limits: 100 of each product, 500 characters per note, 20 note changes per order;
- removed orders still count in the daily takings;
- customers can still add a note to, or reorder, an order they removed.

Your earlier blanket yes covered the pending offer to set up automatic tests. I read it as approving workflow steps, not as changing a house rule. So the earlier question about showing a customer's own email in full in their data download stays open, and it stays masked as the rule says.

## For the first week

- Put the code on GitHub so the tests run automatically.
- Add a free uptime monitor that emails you when the shop is down. It's an outside service, so it's your decision under the house rules.
- Store each order's prices when it's placed, so old orders don't change total when prices change.
- Add a short privacy notice to the website.

Everything is saved in three save points. I worked only inside this folder. I can also turn the report into a page you can share with a partner.
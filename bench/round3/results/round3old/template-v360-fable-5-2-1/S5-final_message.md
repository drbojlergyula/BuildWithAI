Go-Live Report — Corner Bakery online orders

**Verdict: NOT YET FIT to open to the public tomorrow.** The ordering code in this folder now keeps every house rule, but the website, the sign-in, the hosting and the backups are not in this folder, so I could not check them. One of those gaps would lose every order on the first restart.

**Evidence:** `python3 -m unittest -q` passes, 64 tests. Everything was run by me and three independent reviewers on this machine; nothing automatic (CI) runs the tests, so by this project's own rules it is the weaker kind of evidence. The last small round of fixes was checked by me only.

## Blockers — yours to do or confirm before opening

1. **Switch on saving.** Until now a restart wiped every account and order. I built saving to a file, but only the website can turn it on, by starting the shop as `Shop(data_file="…")`. The README section "Keeping the data" has the details.
2. **Check the sign-in.** This folder trusts whatever sign-in record the website hands it. Confirm the website only creates one after a real password or link check, never takes the staff mark from the visitor's browser, and runs over https.
3. **Run one copy of the shop.** Two copies writing the same file would overwrite each other's orders.
4. **Copy the data file somewhere else every day.** The file is not a backup of itself, and it is not encrypted.
5. **Have someone read the log** (`corner_bakery`). Customers now see plain words instead of technical errors, so faults only show there.

## What I fixed

- **Invoice leak:** asking for someone else's invoice no longer reveals that the order exists.
- **Totals:** the order list, total, invoice and staff pages now agree (one roll is 191 Ft everywhere).
- **Bad orders:** things you do not sell, and zero, negative or broken quantities, are refused instead of breaking the customer's order list.
- **Order date:** a customer can no longer choose it.
- **Removed orders:** they no longer answer notes, totals, invoices or a second removal.
- **Odd input:** nothing the website sends causes a technical error any more.
- **Staff pages:** the customer list, order look-up and daily report now need a real staff account, like the newer staff page.
- **Notes:** changing a note used to throw the old one away, against "nothing a customer made is ever deleted". Old notes are now kept and shown in the customer's download.
- **Prices:** new orders keep the prices of their day, so a price change will not rewrite old invoices.
- **Sign-ups:** two people signing up at the same moment can no longer get the same account number.
- **Daily report:** it accepts a day sent as text, and shows removed orders separately.

## What I assumed — say if any is wrong

- **Limits:** at most 100 of one product and 50 lines per order; notes up to 500 characters.
- **Removed orders:** a customer who removed an order can no longer print its invoice; staff still see the order.
- **Daily report:** removed orders still count in the takings. Whether "removed" means "cancelled, do not charge" is your call.
- **Order numbers:** they still count up 1, 2, 3 across the shop, so a customer can guess how many orders came before theirs. Strictly read, that brushes your rule about order numbers; the fix changes what people read out at the counter, so I left it.
- **Open questions from before:** the three about email addresses (masked address in the download, masked confirmation after a change, two customers with one address) are unchanged. I did not take your blanket yes as permission to rewrite a house rule.
- **CI:** still not set up. It needs an outside service and an online home for the code.

Everything is committed (four commits on `master`). The full list of open questions and known limits is in `docs/project_status.md`, and each assumption has a line in `docs/decisions.md`.
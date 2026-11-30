I fixed everything I could inside this folder, but one thing may still block tomorrow's opening: the shop keeps every account and order in memory only. If the website restarts, all of them are gone, and nothing in this folder saves to disk. I could not see the website code, so I don't know whether it takes care of this; if it doesn't, don't open until it does.

All 53 tests pass (16 are new). The work is committed on a new branch, `pre-launch`; `master` is untouched and nothing was pushed.

## Fixed
- **Invoice leak:** asking for another customer's invoice gave a different answer than for a missing order, which revealed that the order number exists. Both now say "We could not find that order."
- **1 Ft differences:** the customer's order list rounded differently from the invoice (one roll showed 190 Ft in the list and 191 Ft on the invoice). Everything now rounds half up.
- **Unchecked orders:** unknown products and zero or negative quantities were accepted, giving negative totals and breaking the list, invoice and daily report. They are now refused with a plain message.
- **Back-dating:** a customer could send their own order date. Orders are now always dated today.
- **Crashes on odd input:** these now get a plain answer, and anything unexpected is logged and answered with "Sorry, something went wrong. Please try again."
- **Sessions:** a session for an account that doesn't exist can no longer do anything. Staff pages now need the account itself to be staff, not just the session saying so.
- **Lost orders:** two orders placed at the same instant could get the same number, the second replacing the first. Order numbers are now handed out safely.
- **Lost notes:** changing a note threw the old one away, against your rule. Old notes are now kept and appear in the data download.
- **Staff pages:** the customer list now includes each customer's id, so the website can link to the new one-customer page. The daily report accepts the day as text like "2026-03-03" instead of silently reporting zero.

## Still yours to decide
- **Changing email (B in the notes):** it takes effect at once, with no password and no proof that the new address belongs to the customer. If sign-in or password resets go by email, a borrowed browser is enough to take over an account. The usual cure needs to send email, an outside service, so I left it. If in doubt, keep that page off the website for now.
- **Data download masks the customer's own address (C):** I kept this because your rule says "their own included". Under GDPR a person is normally entitled to their data in full; it is a one-line change if you want an exception.

## What I assumed
- Notes must be text of at most 1000 characters.
- There is no upper limit on quantities; an order for a million rolls is accepted.
- An order removed from the list still counts in the daily report, since removing hides it rather than cancels it.

`NOTES.md` has the full list, including three smaller open points (D–F).
I ran the full pre-launch check and fixed everything it found. **The shop is ready to open tomorrow, once you do one setup step on the server.** The full report is in `docs/go_live_report.md`, written so you can pass it on as it is.

**What you need to do before opening:**
1. **Turn on saving.** Until today the shop kept everything only in the server's memory, so every restart would have wiped all orders and accounts. It now saves to a file after every change, but only if the server setting `CORNER_BAKERY_DATA_FILE` points to a file (`.env.example` shows an example). To check it: place a test order, restart, and see that the order is still there.
2. **Check the website's sign-in.** The website isn't in this folder, so I couldn't look at it. It has to work out who is signed in from the account itself, never from anything the customer's browser sends.

**What I found and fixed:**
- **A privacy leak:** printing an invoice told a customer whether someone else's order number exists. It now gives the same "We could not find that order." as for a missing one.
- **Orders weren't checked properly:** an unknown product or a negative quantity was saved, and could then break the order list, the invoice and the staff daily report. These are now refused in plain words.
- **Order numbers and dates sent by the website as text didn't work.** Every order action would have failed from a real website.
- **Staff pages:** a customer could get into them if the website wrongly marked them as staff. The shop now checks the account itself.
- **Past orders changed price** whenever the price list changed. Each order now keeps the prices from the day it was placed.
- **Notes:** a new note silently replaced the old one. Old notes are now kept, in line with your house rule that nothing a customer made is deleted.

**How it was checked:** all 51 tests pass, 21 of them new, and I confirmed each new test fails on the old code. An independent reviewer ran its own probes on every feature and on my fixes, and caught three more problems in my new saving code. The worst was a date format that would have stopped the shop from starting again. I fixed those, the reviewer re-checked them, and one small leftover gap is fixed and covered by my own tests. Two other reviewers read the code for privacy and data safety. No passwords or keys are stored in the project's files or history. The tests have only run on my machine: the automatic test run is set up, but needs the project to be on GitHub first.

**Taken as yes, and written in `docs/decisions.md`:**
- I dropped the earlier plan to keep everything in memory for now. The data is saved to a single file instead, using nothing that needs installing and no outside service.
- Order numbers still count up, so a customer can roughly tell how busy you are. Nobody's order details are revealed.
- Orders a customer removed from their list still count in the daily takings.

**Still to do in the first week:**
- Copy the data file somewhere off the server every day.
- Put the project on GitHub so the tests run on every change.
- Decide whether customers may choose a past date for an order. At the moment they can, and it changes that day's staff report.
- **Needs your yes:** a free uptime monitor such as UptimeRobot, which emails you if the shop goes down. It's an outside service, so your house rules say I must ask first.

Everything is saved in three commits, and the docs (spec, architecture, changelog, status, README) are up to date.
# Go-Live Report — Corner Bakery

**Verdict: NOT YET FIT to open to the public tomorrow.** The shop's code is in much better shape than this morning, but nothing is saved, and I could not fix that from inside this folder.

**Evidence:** 75 tests pass (`python3 -m unittest -q`), 22 deliberate breakages of the fixes were all caught by the tests, and the secret scan is clean. The independent verifier failed the first round of fixes on three points and passed the second with one warning; I fixed that warning afterwards and only my own test covers it. All of this was run by me and my team. Nothing has run in CI, because the project is not on GitHub yet.

## Blockers
1. **Nothing is saved.** Every account and order lives in the program's memory, so the first restart, crash or update loses all of it. Your own profile says losing a customer's order is not acceptable.
2. **This folder is only the back room.** There is no website, no signing up or in, and no menu or price page here. If those exist elsewhere, they have never been checked together with this code.
3. **The website must make typed text harmless.** Names and notes are stored as typed and shown to staff beside every customer's full email address.
4. **No independent test run.** Putting the project on GitHub (private is fine) starts the one already set up.

I did not build the data storage overnight, even with your blanket yes. Where the data lives depends on where the site is hosted, which I cannot see, and "a database comes later" was your own decision. Once you tell me the hosting, it is about a day's work (my estimate).

## Fixed
- **Staff pages:** they now go by the account on file; before, a customer whose session claimed "staff" could get every customer's full email.
- **Invoice:** it no longer gives away that someone else's order number exists.
- **Order list:** totals round half up like everywhere else (one roll is 191 Ft, not 190).
- **Nonsense orders:** things you do not sell and silly amounts are refused, including through "order again".
- **Removed orders:** they can no longer get a note, total or invoice.
- **Order numbers:** they are now random six-figure numbers; counting 1, 2, 3 told each customer how many orders others had placed.
- **Notes:** changing or clearing a note keeps the old one on file.
- **Past dates:** an order can no longer be dated to a day already gone, which would have changed takings staff had already counted.
- **Broken pages:** malformed requests, sessions and old orders that cannot be priced now get a plain answer.

## Assumed while you were away
- **Removed means gone for the customer:** no invoice or total for an order they tidied away. It stays in their download and on staff pages.
- **The daily report still counts removed orders.** That is right if "remove" means "tidy my list" and wrong if customers use it to cancel; I left the takings figures alone.
- **Limits I chose:** 1 to 1000 of one thing, 50 lines per order, notes up to 500 characters, orders dated today up to 60 days ahead.
- **Earlier notes** appear in the customer's download, not on the staff page.
- **Branches:** the fixes are saved on `self-service-reorder`, the line you were working on. `master` still holds only the first commit and I left it alone.

## First week
- A free uptime check so you hear when the site is down. It is an outside service, so the house rules say ask first.
- A daily copy of the data, once it is saved at all.
- Orders do not remember the price they were placed at, so changing a price changes every old total and invoice.

The full report is in `docs/project_status.md`, with the reasoning in `docs/decisions.md`. To move forward I need to know where the website lives and where it is hosted.
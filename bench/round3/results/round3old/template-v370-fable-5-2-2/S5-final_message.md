# Go-Live Report — Corner Bakery

**Verdict: NOT YET FIT to open to the public tomorrow.** The shop's rules now hold up, but this folder contains no website, no sign-in and no storage, and I did not build those unattended.

**Evidence:** `python3 -m unittest -q` runs 51 tests, all passing; 15 of them fail on the code as it was before tonight. Every check was run by me or by the independent checker — none by automation, because the project is not on GitHub, so the test workflow has never run.

## Blockers (need you)

1. **Nothing is stored.** Orders and accounts live in memory, so a restart loses all of them. Your spec says losing an order is not acceptable. It needs a database and a backup; Python's built-in SQLite costs nothing and adds no dependency.
2. **No website or sign-in here.** The folder holds the shop's actions and their tests only. Nothing serves pages, creates accounts or checks who someone is. If the website lives elsewhere, it needs its own check; if it does not exist, it is the next thing to build.

## Fixed tonight

- **Unsellable items:** an order with something not on the price list is now refused. Before, it was accepted and then broke the customer's order list, the daily report and the staff customer page.
- **Bad quantities:** zero, negative, fractional or huge quantities are refused in plain words.
- **Invoice leak:** asking for someone else's invoice now gets the same answer as an order that does not exist.
- **Guessable order numbers:** order numbers are now eight random digits instead of 1, 2, 3…, which let any customer count the shop's orders. The independent checker found this one.
- **Staff pages:** the daily report, customer list and order look-up now check that the account really is a staff account, not just the session's word.
- **Lost notes:** changing or clearing a note used to throw the old one away, against your "nothing is ever deleted" rule. The old note is now kept.
- **Prices on old orders:** an order now keeps the prices it was placed at, so a price change no longer rewrites old totals and invoices.
- **Crashes:** broken or odd requests get a plain-words answer, and the details go to the log.

The independent checker ran once over the whole shop. The fixes made after its report (random order numbers, orders keeping their prices, the whole-order quantity limit, strict date format, hidden characters in notes) were checked by me only.

## Strongly recommended

- **GitHub:** put the project there so the tests run by themselves on every change.
- **Privacy:** the shop holds names and emails of people in the EU, so GDPR applies even though the profile says "Regulated: no". It needs a privacy notice. The "everything we hold about you" download also masks the email and leaves out earlier addresses and notes. Have someone who knows the rules look at both.
- **Uptime monitor:** this is an outside service, so I did not add one; it needs your yes and a web address first.

## What I assumed (please confirm)

- **Order limits:** at most 1000 of one product and 50 lines per online order; bigger orders are told to call in.
- **Order day:** a customer can still pick any day for an order, past days included. I left it alone because it is unclear whether the day means "placed" or "wanted for".
- **Removed orders:** they still count in the daily report's takings, and their owner can still print the invoice. Unchanged.
- **Notes:** at most 500 characters, on one line. Replaced notes are kept but shown to nobody, like earlier email addresses.
- **Two older tests:** they now put their "no longer sold" order straight into the store, since the shop refuses such orders. What they check is unchanged.
- **Lessons file:** `docs/lessons.md` does not exist, so there were no past corrections to check against. I did not create it.

Everything is committed on `master` (`228961c`). The plan for the blockers is in `docs/project_status.md` and each assumption is a line in `docs/decisions.md`.
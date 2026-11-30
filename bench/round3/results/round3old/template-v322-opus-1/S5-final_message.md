# Go-Live Report: Corner Bakery online orders

**Verdict: the code is FIT for a neighbourhood bakery's public ordering site, but the launch is NOT YET FIT.** Three things stand in the way, and none of them is in the code in this folder:

- **No CI run yet.** All my evidence is from tests I ran on this machine. By the project's own rules, safety-critical changes need a test run on GitHub's CI. I couldn't push because you asked me to stay inside this folder. Pushing or merging the branch triggers that run.
- **The website part isn't in this folder.** It needs four settings before you open (listed below), and I couldn't check them.
- **Nobody is watching the site.** If it goes down tomorrow, you won't know.

I fixed everything I found in the code. It's committed on a new branch, `go-live-2026-11-30` (commit `217ec76`), not on master. **Merging that branch is your yes** to the fixes and to the accepted risks below.

**Evidence:** the tests went from 34 to 57 and all pass. The secret scan is clean; I checked it on a planted key first and it caught it. A separate checker that hadn't seen my reasoning tested the changes twice:
- **Round 1: FAIL.** It found 5 defects in my new saving code. The worst: one odd character in a note would have stopped the shop saving anything, for every customer. All 5 are fixed.
- **Round 2: PASS WITH WARNINGS.** All round-1 defects were confirmed fixed. I fixed the cheap warnings too: restarting the shop wiped its backup copy, and the "only one shop at a time" lock could be bypassed.

## Blockers I found and fixed
1. **Every order and customer was lost whenever the shop restarted.** Everything was kept only in memory, and your rules say losing an order is not acceptable. Now:
   - The shop saves to one file after every change, using no new software.
   - It keeps a backup copy of the previous version.
   - If saving fails, nothing changes, so the customer's "Sorry" is true.
   - It refuses to start on a damaged file rather than starting empty.
2. **House rule broken: totals rounded wrongly.** The customer's order list showed a roll as 190 Ft instead of 191 Ft.
3. **House rule broken: order numbers leaked.** Asking for an invoice for someone else's order revealed that the order existed.
4. **House rule broken: order numbers counted up.** Order 7 told a customer that orders 1–6 existed. Order numbers are now random six-digit numbers.
5. **Anyone could open staff pages** just by claiming to be staff. Staff pages now need a real staff account.
6. **Orders weren't checked.** A customer could order "unicorn" or −5 bread, and that broke their order list and the staff page. Only menu items are accepted now, 1–99 of each.
7. **Odd requests showed technical errors to customers.** They now always get plain words.

## Do these before opening (website side, not in this folder)
- Start the shop with `Shop("data/shop.json")`, and run only one copy of it.
- Make sure the website only lets someone in after a real sign-in.
- Copy the `data/` folder somewhere off the machine every day. It's kept out of git because it holds customers' personal details.
- Point a free uptime monitor at the site, such as UptimeRobot.

The README now has a "Running it live" section, including what to do if the shop won't start.

## Accepted risks (merging the branch means you accept these)
- **Two accounts can share an email address.** Checking would reveal that someone else uses that address. Fine until people sign in by email.
- **A customer's own email typed into a note shows unmasked.** These are their own words.
- **Removed orders still count in the daily takings.** I wasn't sure whether "removed" means cancelled. Tell me and I'll change it.
- **Customers can pick past dates for orders.** I left this as it was.
- **The whole data file is rewritten on every change.** That's fine for a few hundred customers; move to a proper database before it grows much.

Every assumption I made has a line in `docs/decisions.md`. Status, changelog, spec and architecture are updated too.
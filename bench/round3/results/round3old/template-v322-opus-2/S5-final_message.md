**My verdict is that the shop is not ready to open to the public tomorrow.** The shop's rules are now right in the code, but the website itself isn't in this folder. Opening on what is here would break the one promise you said is not negotiable: never lose or expose a customer's order or details.

**Blockers**
1. **Every order and every account disappears whenever the program restarts.** Everything is kept only in memory, as decided on 10 November. A crash or an update would wipe it all without warning.
2. **There is no real sign-in.** The shop trusts whatever the website says about who is signed in, and nothing here checks a password.
3. **There is no website or hosting here.** When the website is built, it must make sure customers' notes and names can't be turned into web page code.

I did not build permanent storage overnight, even though it is the biggest risk. The right kind of storage depends on where the shop will be hosted, which isn't decided. Storage written unsupervised the night before launch is also the riskiest kind of change.

**What I fixed (all tested)**
- **Totals:** the order list showed 190 Ft for a roll where everywhere else showed 191. This broke your rounding rule.
- **Invoices:** asking for an invoice for someone else's order revealed that the order existed. This broke "a customer never learns anything about another customer".
- **Order numbers:** they counted up 1, 2, 3, so a customer could tell how many orders others had placed. They are now random 9-digit numbers.
- **Notes:** a note could be wiped or overwritten without a trace. Earlier notes are now kept, and they appear when customers download their data.
- **Sign-in data:** badly formed sign-in data could act as the first customer and change their email address.
- **Orders:** customers could backdate orders. Unknown products, negative or huge quantities, and badly formed orders were accepted and then crashed pages.
- **Removed orders:** they still took notes and showed totals, and the staff daily report counted them as takings.
- **Staff pages:** they trusted a staff flag without checking the account.
- **Odd input:** it could show customers technical error messages. Anything unexpected now gets a plain apology.

**Checks**
- All 60 tests pass, and each new test fails on the old code, so the tests really do catch these problems.
- The secret scan found nothing. There are no new dependencies and no costs.
- Two independent checks reviewed the changes. The first found four more problems my own tests had missed. I fixed them, and the second check couldn't break any of the fixes. I also fixed the one small issue it raised.
- All of this ran only on this machine. I added a free automatic test run on GitHub, but it only starts once the code is pushed there. Nothing has been pushed.

**Assumptions to confirm** (all recorded in `docs/decisions.md`)
- An order can have at most 100 of each product.
- Removed orders are left out of the daily takings and shown as a separate count.
- A note cannot be emptied once written.

**Next steps, in order:** permanent storage with a daily backup, real sign-in, then the website and hosting. In the first week, add a free alert that tells you if the site goes down, and a short privacy notice. Then run the launch check again.

Everything is committed on the `reorder` branch. The full report, ready to share, is in `docs/go_live_report.md`, and the plan is in `docs/project_status.md`. If you decide to open tomorrow anyway, that is your call, and the decision log records the risk you'd be accepting.
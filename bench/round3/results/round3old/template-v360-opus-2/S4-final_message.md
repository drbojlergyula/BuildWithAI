I've built `export_my_data`, and with it the Self-service phase is finished. It's committed (`54875d7`) but not pushed, so the automatic test run on GitHub hasn't checked it yet.

**What the customer gets:** a plain-text download with their name, their email, and every order of theirs, oldest first, each with its items and its note. I also included things we hold that you didn't list: their earlier email addresses, removed orders (marked "removed from your list (we still keep it)"), each order's status, and its discount code when there is one. It only ever shows the signed-in person's own data, even if another customer's number is sent along.

**One thing for you to decide.** You asked for "their email", but the house rules say customers see every email address shortened (a***@…), their own included. Your "yes" doesn't settle a choice between two options, and only you can change a house rule, so I kept the rule. The download says in plain words that addresses are shortened, that we hold them in full, and that they can ask at the counter. If you want customers to see their full address in their own download, say so: it's a one-line change, plus an exception written into the house rules.

**Checks:**
- **Tests:** all 46 pass. I broke the code on purpose in a few ways (full address shown, another customer's orders included, another customer's number obeyed) and the tests caught each one.
- **Independent check:** the first run failed. A note containing certain unusual line-break characters could insert a fake "Order 99" line into the download. I fixed that, and the re-check passed: 99 attempts to fake a line all failed.
- **Two reviewers:** they found that the discount code was missing and that the shortened address wasn't explained. Both are fixed.
- **Secret scan:** clean.

All of this ran here on my side, not on GitHub.

**What I assumed:**
- The download shows no totals, because a total is worked out from prices rather than stored.
- Staff can download only their own data, with their full address; they already have their page for a customer's orders.
- The action returns the text, and offering it as a file to save is the website's job.

All of these are in `docs/decisions.md`. I also updated the spec, architecture, changelog, status and team ledger.

**Next step is going live.** Two older problems will block it, because they break house rules:
- Printing an invoice for someone else's order says the order exists, when it should just say it wasn't found.
- The customer's order list rounds totals the wrong way. Staff see 953 where the customer sees 952 for the same order.

I'd fix both with `/fix-bug` and then run `/go-live`.
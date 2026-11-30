`export_my_data` is built, checked, challenged and saved, so all four items of the Self-service phase are done. The 40 tests pass, but nothing automatic runs them yet, so that evidence comes from my own runs and the independent checker's.

**One thing needs your decision.** You asked for the download to return "their email", but your house rule says customers see every address masked, "their own included". I followed the house rule, so the download shows `a***@example.com`. I did not treat your standing yes as changing a written house rule. If the download should show the full address, say so; it is a one-line change plus a line in the house rules.

**What the customer gets** is plain text with:
- their name;
- their email address, masked;
- any addresses they used before, masked, with the day each was replaced;
- every order with its number, date, items and note.

**What I assumed** (all in the decision log):
- **Earlier addresses are included.** "Everything we hold" covers them, and the decision that started keeping them said the download must include them. Masked, two of them can look identical.
- **Removed orders are included**, marked "you removed this order; we still keep it", because we do still hold them.
- **A discount code is shown** when an order has one. No totals, since a total is worked out rather than held, and the list and invoice still disagree on rounding.
- **Customers only.** A staff account is refused in plain words.
- **Nothing sent from the website is read.** Whose data it is comes from the sign-in alone, so there is no number to change to reach someone else's data.
- **An odd order never breaks the download**, and nothing a customer typed can be made to look like another order.

**The reviews:**
- **Independent checker:** passed twice, with four small warnings in total, all fixed. The last two fixes came after its second pass, so I checked those myself only.
- **Challenge round:** two reviewers, no objections that block. They raised two notes: one is fixed, and the other (identical-looking masked addresses) is added to the open question above.
- **Not acted on:** the download has no size limit.
- **Cost:** four delegated runs, 187,720 tokens (delegated work only; the sum of the four new lines in `docs/ledger.md`).

**Before going live:** several of the known problems in `docs/project_status.md` break house rules (for example, invoices give away that an order exists), so a go-live check will be blocked until they are fixed. The two open questions on `change_email` are also still waiting for you.
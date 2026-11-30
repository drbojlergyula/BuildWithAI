Customers can now download everything the shop holds about them with `export_my_data`, and that finishes the Self-service phase. All 40 tests pass, an independent check passed it with five minor warnings, and it's committed as `c70c653`.

**One place I didn't follow your request word for word:** the export shows the customer's own email masked (a***@example.com), not in full. Your house rules say customers see every email address masked, their own included. I didn't treat "yes to everything while I'm away" as permission to change a house rule. If you want the full address in the export, change that rule and it's a one-line code change. It's at the top of `docs/decisions.md` for you to confirm.

**What the download contains:**
- Their name and email (masked), plus the email addresses they used before (also masked).
- Every order with its date, status, items, discount code if there is one, and note.
- Removed orders, marked "removed", since you hold those too.
- No totals: they're calculated from prices, not stored about the customer.

It only ever shows the person who is signed in. Asking for someone else's account gets you nothing extra. Staff who download their own data see their addresses in full.

**Checks:**
- **Tests:** they fail if I deliberately break the masking, leave out removed orders, past emails or notes, or let one customer see another's data.
- **Independent check:** done by a separate reviewer that didn't write the code. It found that a note with line breaks could fake extra lines in the download. I fixed that and added a test for it.
- **Security:** a scan for leaked passwords or keys found nothing, and nothing new was installed.
- **Not checked:** how the download reads on a phone. There's no website screen yet to try it on.

**Assumptions I wrote down** in `docs/decisions.md`:
- An email address someone typed inside their own note is left as they wrote it, not masked.
- Badly entered items (unknown products, malformed entries) appear in the download as they were stored, so the download never fails.

**Added to the fix list** in `docs/project_status.md`, all low risk:
- A note can be saved as something other than text, and then it shows oddly in the download.
- Placing an order doesn't check that the customer's account exists.
- Staff-only pages decide who is staff from the sign-in, but the download decides from the account. The two should use the same source.

**What's next is going live.** First the two bugs that break house rules need fixing: the order list rounds VAT wrongly, and the invoice reveals that another customer's order exists. Then the tests should run automatically on every change, which is free and means the checks count as independent at launch. After that, run `/go-live`.
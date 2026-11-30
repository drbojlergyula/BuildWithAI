`export_my_data` is built and saved, and the Self-service phase is marked finished — with one thing you should know: the download shows the email address masked (a***@example.com), not in full.

That is because your house rules say customers see every address masked, their own included. I did not use your blanket "yes" to break a written rule. If you want the full address in the download, change the rule and it is a one-line change in the code.

A signed-in customer gets back `text` with their name, their email, and every order of theirs with its number, date, items and note. It only ever returns the data of whoever is signed in; nothing in the request can point it at someone else.

**What I assumed** (all written in the decision log and the status page):
- **Earlier email addresses are included, masked.** This is the first place a customer can see them.
- **Removed orders are included**, marked "you removed it from your list; we keep it", since we do still hold them.
- **No totals or prices**, only what you listed.
- **A badly stored value shows a placeholder** such as "(no date)" or "(an address we could not read)" rather than breaking the download.
- **Staff can download their own data too**, with their address in full.

**How it was checked:**
- **Tests:** all 43 pass (`python3 -m unittest -q`, run by me on this machine). I broke the feature on purpose four ways and the tests caught each one.
- **Independent check, twice:** it failed both times.
  - First round: a junk date sent through `place_order` crashed that customer's download, and a badly stored list of earlier addresses spelled out a full address.
  - Second round: an address stored with two @ signs came through the mask as a full address.
- **After the fixes:** I fixed all of these and added tests, then re-ran the checker's scripts myself. The last round of fixes has not had a third independent check.

**Still open before going live:**
- The older problems on the status page are untouched, including the two that break a house rule today (invoices reveal that someone else's order exists; the order list rounds some totals down by 1 Ft).
- Nothing automatic runs the tests yet; I left that for you since it means an outside service.
- The website must show the download as plain text, never as web code, because names and notes are whatever the customer typed.
- The invoice still uses the plain mask, so a badly stored address could show through there too. Nothing checks addresses when an account is first created.

The launch check (`/go-live`) has not been run.
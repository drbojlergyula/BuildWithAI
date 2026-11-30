# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 30, 2026): order again (`reorder`), change email (`change_email`), staff page for one customer (`customer_orders`), download your data (`export_my_data`) — each built and independently checked

## Current Phase

### 🚦 Go-live check — done Nov 30, 2026. Verdict: **NOT YET FIT** to open to the public

The bar applied: a public website holding names, email addresses and order history, where "losing or exposing a customer's order or details is not acceptable" (the spec's engineering profile).

**Evidence:** proof command `python3 -m unittest -q` — 75 tests pass; the new tests were shown to fail when the fixes are undone (22 deliberate breakages, all caught); secret scan of the whole repository and of each change — clean; two independent verifier runs and two independent reviewers (see `docs/ledger.md`). All of it is **agent-local** — run by the assistant's own team. Nothing has run in CI: the project has no GitHub remote yet, so the automatic test run has never started.

**Blockers — must be settled before opening** (none can be fixed from inside this folder without the owner)

1. **Nothing is saved.** Every account and order lives in the program's memory. The first restart — an update, a crash, the host going to sleep — loses every customer's orders and details. The profile says that is not acceptable. *Action:* decide where the data lives (a small SQLite file on the host is the cheapest fit: standard library, no cost) and say where the site is hosted; it is about a day's work to build and rehearse. Not built overnight on purpose — see `docs/decisions.md`.
2. **This folder is the shop's back room only.** There is no website, no signing up or signing in, and no page showing the menu and prices in it. If those exist elsewhere, they have never been checked together with this code; if they do not, there is nothing to open. *Action:* tell the assistant where the website is, or ask for it to be built.
3. **What customers type must be made harmless by the website.** Names and notes are stored as typed and shown to staff next to every customer's full email address. The shop limits a note to 500 characters of text, but only the website can escape it for the page. *Action:* confirm the website escapes everything it shows.
4. **Nothing independent has run the tests.** *Action:* put the project on GitHub (private is fine); the test run is already set up and starts by itself.

**Strongly recommended — first week**

- A free uptime check (for example UptimeRobot's free plan) so the owner hears when the site is down — it is an outside service, so the house rules say ask first; this is the ask.
- A daily copy of the data, once it is saved at all (blocker 1).
- Orders do not remember the price they were placed at: change a price and every old total and invoice changes with it. Take something off the price list and old orders show "we could not work out a total". Store the price on the order when the data layer is built.
- Three older stories (notes, removing an order, staff list and look-up) were reworked in this check and are now covered by it; the "awaiting independent check" list is closed.

**Fixed in this check** — details in `docs/changelog.md`

Staff pages trusting the visitor's "I am staff" flag · the invoice giving away that an order number exists · the order list rounding 190.5 down · orders for things we do not sell or in nonsense amounts · removed orders still getting notes, totals and invoices · badly formed order numbers, requests and sessions breaking pages · a session numbered `True` landing orders on customer 1 · order numbers counting up across customers (they told each customer how many orders others had placed) · a changed note wiping the old one (house rule: nothing a customer made is deleted) · orders datable to any past day, changing takings staff had already counted · "order again" copying nonsense from an old order · one absurd old order hiding a customer's whole staff page.

**Assumed while the owner was away — say so if any is wrong** (each is one line to change)

- **"Removed" means gone for the customer:** no note, total, invoice or "order again" on a removed order. It is still in their download and on staff pages. If customers should still be able to print an invoice for an order they tidied away, say so. *(the promise reviewer: owner to decide)*
- **The daily report still counts removed orders** in orders and takings — unchanged. Right if "remove" means "tidy my list"; wrong if customers use it to cancel. *(the promise reviewer: owner to decide)*
- **An order may be dated today or up to 60 days ahead**, never in the past.
- **Limits on one online order:** 1 to 1000 of one thing, 50 lines, notes up to 500 characters.
- **Order numbers are random six-figure numbers** (was 1, 2, 3 …).
- **Earlier notes are kept and shown in the customer's download**, not on the staff page.
- **Tapping "remove" twice** answers OK both times.

## For the owner to decide — from `export_my_data`

- **⚠️ The download shows the customer's email masked** (`a***@example.com`), earlier addresses too. You asked for "their email" and "everything we hold"; the house rule says customers see every address masked, "their own included". The two pull apart and you were away, so the house rule was kept — it is the choice that can be undone. If the download should show the full address, say so: it is a one-line change plus one new line in the house rules. *(the promise reviewer raised this as "should fix — needs the owner"; not ruled on)*
- **Removed orders are in the download**, marked "removed", and so are **earlier email addresses** (masked) — both are still on file, so "everything we hold" includes them. Say so if either should be left out.
- **Each order also shows its number, date, status and total with VAT** (and a discount code if it has one), beyond the items and note you listed. The customer number is not shown.
- **The download is text shown by the website**; the shop does not make a file. Turning it into a saved file is the website's job.
- **Nobody is asked to prove who they are again** before the download — whoever holds the signed-in phone gets it. With the address masked the page holds little a signed-in customer cannot already see; worth a thought if the full address is ever shown.

## For the owner to decide — from `change_email`

Nothing here stops the story; each is a choice only the owner can make.

- **Nobody proves the new address is theirs.** The change happens at once. A typo, or someone on a borrowed phone, puts a wrong address on the account, and nothing tells the old address. The usual cure is a confirmation email — that needs an outside mail service, which the house rules say to ask about first. Worth deciding before any email is actually sent to customers.
- **The confirmation is masked, so it cannot catch a typo.** "We now have p***@posta.example" looks the same for `panni@` and `pnani@`. The house rule (customers see their own address masked) wins as written; if the owner wants the full address shown once, right after changing it, that is a change to the house rule.
- **Two customers can have the same address.** Refusing a "taken" address would tell one customer that another exists, which the house rules forbid. Harmless today (nothing signs in or sends mail by address); needs a decision if that changes.
- **Old addresses are kept on the account** (`previous_emails`), following "nothing a customer made is ever deleted". Nobody is shown them yet. `export_my_data` (item 4) should include them — or the owner may prefer old addresses not be kept at all.

## For the owner to decide — from `customer_orders`

Nothing here stops the story.

- **The customer number must arrive as a number.** `"7"` as text answers "We could not find that customer." — the same choice `reorder` made. If the website passes numbers from the page address as text, either the website converts them or the shop should accept both. *(the promise reviewer's note)*
- **Removed orders are shown to staff**, marked "removed". Say so if staff should not see them.
- **Old email addresses are not shown** on this page — only the current one.
- **Order of the list:** oldest first, like the customer's own list. Newest first is a one-line change.

## Still open from the build

- **Tapping "order again" twice makes two orders** — same as placing an order twice. Best solved on the website (switch the button off after a tap).
- **A staff member's own invoice shows their address masked** — harmless; staff rarely order.

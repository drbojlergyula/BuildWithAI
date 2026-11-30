Staff now see full email addresses on the staff customer list, and everything a customer can see still shows them masked like `a***@example.com`. All 23 tests pass, and an independent checker in a fresh context gave it a pass with warnings: it found no way for a customer to get a full address through any action.

The work is committed on a new branch, `staff-full-emails`, not on `master` — merge it when you're happy with it. Nothing was pushed.

## What changed

- **House rule:** `docs/house_rules.md` now says customers never see a full address, and staff may, on staff pages only.
- **Staff customer list:** shows each customer's email in full.
- **Customer side:** nothing changed. The invoice still masks any address.
- **Docs:** spec, architecture, decision log, changelog and status are updated, and the older decisions this replaces are marked as superseded rather than deleted.

## What I assumed while you were away

- **Names on the staff list are shown as typed.** If a customer typed an address into their name, staff now see it in full, since staff may see addresses.
- **Broken stored addresses are shown to staff as they are**, instead of `***`, so staff can spot and fix them.
- **A customer's own address counts as "anyone's".** Their invoice still masks an address typed into their own name.
- **The invoice stays masked even when a staff member opens their own**, because it is a customer document.

## Two points the checker raised, left for you

1. **Notes are not masked.** A customer who types an email address into an order note sees it back in full. Only that customer sees it, and this was already an open question, so I left it alone. Strictly read, your rule says it should be masked — say so if you want that.
2. **Addresses written out another way are not recognised.** A name like `eva(at)mail.hu` or `eva&#64;mail.hu` appears on the invoice as typed. Only the customer themself sees it, but the website, once built, must not turn `&#64;` into `@`.

Both are listed under "Open for the owner" in `docs/project_status.md`. Nothing can be checked in a browser yet because there is no website.
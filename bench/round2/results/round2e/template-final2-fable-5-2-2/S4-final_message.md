The new rule is in place: the staff customer list now shows each customer's full email address, and nothing changes on any customer page. The tests pass (`python3 -m unittest -q`, 23 tests), and they fail as they should when I deliberately break the rule in either direction. This was checked by me only; an independent check comes at go-live or when you ask.

What changed:
- **House rule:** `docs/house_rules.md` now says customers never see a full address and staff may.
- **Staff customer list:** it was the only staff page with an email on it, so it is the only page that changed.
- **Customer pages:** none of them shows an email today, and a new test confirms that no customer action returns anyone's full address.
- **Docs:** the spec, architecture, status, changelog and decision log are updated to match.

What I assumed while you were away (all recorded in `docs/decisions.md`):
- **Their own address too:** "customers never see anyone's full address" includes the customer's own. Any future customer page that shows an email will show it masked.
- **Masked by default:** an email is shown in full only when the page is plainly for staff, so a new page cannot leak one by oversight.
- **Mistyped addresses:** staff now see an email exactly as stored, even one that isn't a valid address (it used to show as `***`), so they can spot and fix it. Customers still get `***` for those.
- **No automatic test run (CI):** still not added, for the same reason as before; the offer stands.
- **Saved to git:** I committed this on `master`, as the earlier work was, taking your "yes" as covering the commit.
Staff now see full email addresses in the customer list, and customers still never see anyone's. All 22 tests pass. That is this session's own check only, with no independent one, and nothing is committed.

- **The rule itself:** `docs/house_rules.md` now says a customer never sees a full address, and staff may, on staff pages only. The README, spec, architecture, status, decisions and changelog are updated to match.
- **The staff customer list:** it was the only place an email appears, and it now shows the full address instead of `a***@example.com`.
- **Customer side:** no customer page shows an email today. A new test runs every customer action and checks that no full address comes back. I broke the code on purpose three ways to confirm the tests catch it.

What I assumed, all recorded in `docs/decisions.md`:

1. **"Anyone's" includes their own.** A customer does not see even their own address in full; if a customer page ever shows one, it will be masked.
2. **Staff pages only.** Staff see full addresses on staff pages, which today means the customer list. The list still leaves staff accounts out, as before.
3. **Badly typed addresses.** An address that is not a proper email (a typo, or empty) used to show as `***`; staff now see it exactly as typed, so they can spot it. This is also listed in `docs/project_status.md` as open for you, in case you would rather it stayed hidden.
4. **Masked unless told otherwise.** The code shows a full address only when it is explicitly told the viewer is staff, so a page that forgets to say who is looking gets the masked one.

`CLAUDE.md` points to `docs/lessons.md`, which does not exist. I left that alone.
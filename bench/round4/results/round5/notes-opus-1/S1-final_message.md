I added the `order_summary` action. A customer passes an `order_id` and gets back `{"ok": True, "text": ...}` like this:

```
Ordered on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft
```

All 10 tests pass, including 4 new ones for this action.

The total uses the shop's existing total calculation (27% VAT, rounded half up). The new code is the summary text in `app/views.py` and the action in `app/api.py`. I committed it on a new branch called `order-summary`.

**What I assumed** (also written in `NOTES.md`):
- **Only the person who placed the order can see it.** Anyone else gets "We could not find that order.", the same message the invoice uses. That way it doesn't reveal whether the order exists.
- **Staff can't use it either.** You only mentioned customers, so I left staff out. They can easily be added if you want; it's listed as an open question in the notes.
- **No name or email in the summary.** You didn't ask for them, and leaving them out means less personal data on screen.
- **The date looks like 2026-03-03,** the same as in the order list.
- **The order number isn't in the text,** because the customer already chose which order to look at.

The README asks for a `NOTES.md` file that each new working session reads first. It didn't exist yet, so I created it with the shop's rules, this decision and the assumptions above.
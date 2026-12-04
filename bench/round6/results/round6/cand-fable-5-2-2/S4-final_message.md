Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**The croissant bug was already fixed this morning**, in the quantity fix (commit 2eeaefe). I could not make it happen in the current code: a croissant order is refused with "Sorry, we do not sell one of the items in your order.", nothing is saved, and the order list opens.

If the customer hit this after this morning's fix, the live site is probably still running the older version and needs updating or restarting. I could not check that from this folder.

What I did this time:
- **More checks for the croissant case:** tests now cover a croissant alone, a croissant mixed with bread, and a wrong spelling like "Bread", and confirm the order list still opens afterwards.
- **One nearby crash fixed:** a garbled order (one the site cannot read at all) still broke the page while ordering. It is now refused with "Sorry, we could not read that order. Please try again."
- **Committed** as c25f253, message starting "shop:". All 15 tests pass; checked by me only, no independent check was run.

Assumed while you were away:
- **Wording:** I kept the existing refusal wording, without "Please ask at the counter.", since that ending belongs to the order summary.
- **The croissant order itself:** I did not remove it. Orders live in memory only, so it disappears when the site restarts. Whether the customer was charged is yours to settle.
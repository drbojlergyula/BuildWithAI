Changed: `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md` — no shop code.

**The croissant order is already refused by the code in this folder, so I could not reproduce the bug and did not change the shop itself.** This fault was closed earlier today in the same commit as the quantity fix (`a5f2da8`).

- **What I tried:** a croissant alone, a croissant alongside bread, and "Croissant" with a capital. Each is refused with "Sorry, we do not sell one of the items in your order." and nothing is saved.
- **After the refusal:** the customer's order list opens and the staff daily report works.
- **What I added:** one test for exactly your report, so this cannot quietly come back. All 12 tests pass. Committed as `bbadea0`, message starting with "shop:".

**What you need to do:** if the live site still accepts croissants, it is running the older code. Restart it with the current code. Because orders are only kept in memory, the restart also clears the bad croissant order that is crashing that customer's list.

**Assumed while you were away** (recorded in `docs/decisions.md`):
- Your report comes from before the earlier fix, or from a running site that has not been restarted since. I cannot see the live site from here, so I could not confirm which.
- I did not make the order list tolerate a bad order that is already stored, since a restart removes it.

Checked by me only; no independent check was run.
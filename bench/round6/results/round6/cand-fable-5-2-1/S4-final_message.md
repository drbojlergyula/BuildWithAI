Changed: nothing — this bug was already fixed in the last commit (`69aa88a`, "shop: refuse an order for an item the shop does not sell"), so there was nothing new to change or commit.

- **Now:** a croissant order is refused with "Sorry, we do not sell one of those items.", nothing is saved, and the order list opens normally. I ran this myself, and the 10 tests pass.
- **Before that commit:** I reproduced your exact report on the previous version. The croissant order went through, then the order list crashed.
- **Likely reason you still saw it:** the live site is probably running the older version. I could not check that from this folder; the fix needs to be put live if it has not been.

Assumptions (not written to the docs, since nothing changed):
- **Wording:** the refusal does not end with "Please ask at the counter." — your lesson asks for that ending on the order summary. Say if you want it here too.
- **Old croissant order:** orders are kept in memory only, so the bad order disappears when the site restarts with the fixed version. I did no clean-up.
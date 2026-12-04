Changed: nothing — no files touched, nothing committed.

**This bug is already fixed, and I could not make it happen again.** The fix went in with this morning's quantity fix (commit `a35665f`).

- **What I tried:** I ordered a croissant nine different ways (alone, mixed in with bread, capitalised, and so on). Every one was refused, eight with "Sorry, we do not sell one of the items in your order." and one odd-shaped one with "Sorry, we could not read your order. Please try again."
- **After the refusals:** nothing was kept, and the order list and the daily report both opened normally.
- **Tests:** all 11 existing tests pass, including one that already covers the croissant case.

**Why the customer may still have seen it:**
- **Before the fix:** their order was placed before this morning's fix was running.
- **Site not restarted:** the live site may still be running the old code. Orders are kept only in memory, so a restart both loads the fix and clears the bad croissant order that is crashing that customer's list.

**What I assumed:**
- Your report describes the same bug as this morning's, not a new way in. I found no new way in.
- I did not add a duplicate test or a changelog entry, since nothing changed.
- I did not make the order list cope with an order for an unknown item. No such order can be placed any more, and what total to show for one is your call.

**One thing for you to do:** check that the live site has been restarted since this morning's fix. If the croissant order still happens after that, I need the exact steps the customer took.
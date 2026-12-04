Changed: nothing — no files touched, no commit.

I could not reproduce this: the shop already refuses a croissant. The fix went in this morning with the -2 rolls fix (commit `af90637`), which also covered items we do not sell.

- **Checked now:** an order for a croissant, alone or mixed with bread, is refused with "Sorry, we do not sell one of the items in your order." Nothing is saved and the order list opens normally. All 10 tests pass, including one for exactly this case.
- **Likely cause of what the customer saw:** the live site is probably still running the code from before this morning's fix, or the croissant order was placed before it. I can't see the live site from this folder, so this is my assumption.
- **What to do:** restart the site so it picks up the fix. Orders are kept in memory only, so a restart also clears the stored croissant order — and every other order placed since the last start.

If the customer placed the order after the site was restarted on the new code, tell me exactly what they ordered, because then there is a route I have not found.
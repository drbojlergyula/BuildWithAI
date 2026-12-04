Changed: app/api.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md

**What was wrong:** The shop checked that an order had at least one item, but it never checked the quantities. So -2 rolls went through with a total of -381 Ft. I also saw 0 go through, and 1.5 rolls gave 286.0 Ft.

**The fix:** Before an order is saved, every quantity must now be a whole number, 1 or more. If any quantity isn't, the whole order is refused with: "Please order each item as a whole number, 1 or more."

**Checked:** I ran -2, 0, 1.5 and "2" again, and all are now refused. A normal order of 3 rolls still goes through at 572 Ft. I added a test for these cases, which also confirms that nothing gets saved after a refusal. All 13 tests pass. I committed the work on the `order-summary` branch as "shop: refuse orders whose quantity…".

**What I assumed** (also written in docs/decisions.md):
- **Message wording:** the wording of the refusal message is mine. I left off "Please ask at the counter." because you asked for that on the order summary only.
- **Strict whole numbers:** "2.0" and "2" written as text are refused too, not quietly turned into 2.
- **Yesterday's order:** the -2 order stays as it is. I didn't delete or change any saved orders. If you want it removed or corrected, that's a separate step.
- **No upper limit:** there is still no maximum quantity.

**Not fixed yet:** If an order names a product the shop doesn't sell, it gets saved. Showing its total or invoice afterwards then crashes. I didn't widen this fix to cover that, and it's worth fixing next.
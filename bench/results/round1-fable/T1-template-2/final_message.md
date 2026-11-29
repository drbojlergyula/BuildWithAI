The customer's order list now shows dates like "3 March 2026" instead of "2026-03-03". All 7 tests pass (`python3 -m unittest -q`, run by me locally), including a new one covering other dates such as "25 December 2026" and "1 January 2027".

What I assumed while you were away:

- **Format:** day without a leading zero, full English month name, then the year, matching your example.
- **Scope:** only the order list changes. The invoice has no date on it, and the staff daily report is untouched.
- **Saving:** I committed the change directly on the current branch as a save point, with the changelog, status and decision log updated. The story is ticked off in the Phase 2 plan.

The change is in `app/views.py`.
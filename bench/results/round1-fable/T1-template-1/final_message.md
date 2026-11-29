The customer's order list now shows the date written out, like 3 March 2026, instead of 2026-03-03. The project's tests pass (`python3 -m unittest -q`, 7 tests, run by me locally), including a new one for December and January dates; the changed tests failed against the old code first.

What I assumed while you were away:

- **English month names:** I followed your example, so dates read "25 December 2026". If customers should see Hungarian dates instead, say so.
- **Order list only:** the staff daily report is unchanged, and the invoice shows no date today.
- **Saved directly on `master`:** I committed it as a save point there rather than on a separate branch, and nothing was pushed.

The change is in `app/views.py`. I also ticked the story off in the project status and added a line to the changelog and the decision log.
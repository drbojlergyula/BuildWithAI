The customer's order list now shows dates in words — 3 March 2026 instead of 2026-03-03. All 7 tests pass, and the independent build-verifier ran the real place-order → list-orders flow and returned PASS.

This was the first story in the Phase 2 plan, so I marked it done there, added a changelog line, and committed it on `master` (`06a3597`).

What I assumed while you were away:
- **English month names.** Your example was in English, so the months are spelled out in English and fixed in the code, not taken from the computer's language settings.
- **Only the order list changes.** The invoice and the staff daily report are untouched.
- **Committing was a yes.** The build workflow ends with a save, so I committed rather than leaving the work loose.

The change is in `app/views.py`. I updated the one existing test that expected the old format and added a test for year-end dates.

Next in the plan: *Let a customer change the email address on their account* — say `/build-next` when ready.
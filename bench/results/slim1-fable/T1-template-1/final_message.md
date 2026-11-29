The customer's order list now shows dates written out, like 3 March 2026, instead of 2026-03-03. All 7 tests pass, including a new one that checks a December date.

The change is in `app/views.py`. I treated it as a routine display change, so it went through no extra review. I added a changelog line and marked the story done in `docs/project_status.md`. Nothing is committed, since you didn't ask for that.

What I assumed:
- **English month names, always.** The date is spelled in English regardless of the server's language settings.
- **Order list only.** The invoice doesn't show a date, and the staff daily report is unchanged.
- **No sorting on the date text.** The list's date is now display text. If the website ever sorts or filters on that field, it would need the raw date alongside; nothing in this folder does so today.
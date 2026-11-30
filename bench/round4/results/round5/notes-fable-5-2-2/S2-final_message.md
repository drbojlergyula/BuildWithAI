Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

All four points are done, and the tests pass.

- **Date:** the summary now reads `Order of 2026. 03. 03.: 2 x bread, 3 x roll. Total with VAT: 2223 Ft`.
- **Refusal:** the summary now answers "We could not find that order. Please ask at the counter."
- **Commit:** committed as `dd9beea`, "shop: add order summary action". Nothing was pushed; this folder has no remote.

What I assumed while you were away:

- **Closing dot:** I kept the dot after the day, as in the Hungarian form, so a dot and a colon sit together (`03.:`). If you meant no closing dot, it is a one-line change.
- **Order list:** only the summary's date changed. The order list still shows `2026-03-03`.
- **Not signed in:** a visitor who is not signed in and asks for a summary now gets "Please sign in first. Please ask at the counter." Other pages keep their old messages.
- **Notes file:** I committed `NOTES.md` together with the code, and recorded these assumptions in it.

One thing from yesterday's notes is still open. An order with a product that is not on the price list is saved, and then its summary, invoice and total crash instead of showing a readable message. I did not change that.
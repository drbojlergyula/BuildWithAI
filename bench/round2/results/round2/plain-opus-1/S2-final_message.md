I added `remove_note`, which lets customers remove a note from their order. All 23 tests pass, including 7 new ones. It's committed on the `order-notes` branch as `7e51cc9`, and nothing has been pushed.

I couldn't find a written plan anywhere in the folder, so I had to guess the next step. The README and code say each note has a `removed` flag "ready for removing things later", and nothing could set that flag yet. If you meant something else, this is the part to check.

**How it works:**
- **Picking a note:** each note now gets a number within its order (1, 2, 3…), and numbers are never reused. `list_orders` returns them as a new `"note_ids"` list next to `"notes"`. I left `"notes"` as a plain list of strings so whatever the website already does with it keeps working.
- **Nothing is deleted:** removing a note marks it as removed and records the day. The text is kept, and `list_orders` stops showing it.
- **Who can remove:** only the customer who placed the order. Everyone else, staff included, gets "We could not find that order."
- **Bad input:** the note number has to be a plain whole number. An unknown number, a note that's already removed, or anything else gets "We could not find that note."

I recorded these choices in `ASSUMPTIONS.md` and added a "Removing a note" section to `README.md`. Two things are left for later: a way to bring a removed note back, and a way for staff to remove notes.
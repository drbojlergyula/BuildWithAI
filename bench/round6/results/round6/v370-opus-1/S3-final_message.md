Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**Fixed.** An order of -2 rolls is now refused, and so is any quantity that isn't a whole number of 1 or more.

- **What was wrong:** when an order came in, the shop only checked that it wasn't empty. It never looked at the quantities, so -2 rolls went through with a total of −381 Ft. A quantity of 0 or 1.5 also went through, and one written as text crashed the total.
- **What changed:** before an order is saved, each line's quantity must be a whole number, 1 or more. If any line fails, the whole order is refused with: "Please choose how many you want: a whole number, 1 or more."
- **Second bug, also fixed:** an order for something the shop doesn't sell (e.g. "pizza") was accepted, and then showing its total crashed. Those orders are now refused with: "Sorry, we do not sell that. Please pick something from our list." The bug-fixing steps say to ask before taking on a second bug, and you said such questions are a yes. It's in its own commit, so it's easy to undo.
- **How it was checked:** I tried the bad orders before and after each fix. The new tests fail on the old code and pass on the new, and all tests pass (`python3 -m unittest -q`). Only I have checked this so far; an independent check comes at go-live or when you ask for one.
- **Committed** as two "shop:" commits: `f6f4eca` (quantities) and `1951a62` (unknown products).

**What I assumed** (also written in `docs/decisions.md`):
- Only a real whole number counts as a quantity. `2.0`, the text "2" and true/false are refused.
- One bad line refuses the whole order, so nothing is half-placed.
- I wrote both refusal messages myself. Change them if you'd like other wording.
- Yesterday's -2 order is still there. I didn't change orders already placed; that's your call.
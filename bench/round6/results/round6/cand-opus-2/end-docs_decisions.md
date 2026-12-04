# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-12-04 — Added a GitHub workflow that runs the tests (`python3 -m unittest -q`) on every push, so test results no longer rest on the assistant's word alone — owner's standing yes while away; free on GitHub, nothing installed

- 2026-12-04 — Pick-up reminder (`reminder`) reads, on one line: "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft" — date in the same form as the order summary, total with VAT in whole forints like everywhere else. Only the customer's own orders; anyone else (staff included), a missing order or no order number gets "We could not find that order." — same as order total and invoice; the counter line stays only on the order summary. It works for any of the customer's orders whatever its status, since nothing marks an order as collected yet. The reminder is text the website shows; nothing is sent by email or SMS (that would be an outside service) (all assumed, owner away)

- 2026-12-04 — Only products on the price list can be ordered, spelled exactly as there ("Bread" with a capital is refused too); one unknown item refuses the whole order. The refusal lists what we sell so the customer can fix it on the spot, and has no counter line (that is only for the order summary). Product names are checked before quantities. Orders already holding an unknown item are not repaired: everything is in memory, so a restart clears them (assumed, owner away)
- 2026-12-04 — Order quantities must be whole numbers of 1 or more, given as numbers: -2, 0, 1.5, 2.0, "3" (text) and yes/no values are all refused, and one bad line refuses the whole order (nothing is half-placed). The refusal reads "Each item needs a whole number of at least 1. Please check your order." with no counter line, since that line is only for the order summary. No upper limit was added (assumed, owner away)
- 2026-12-04 — Order summary date reads "2026. 03. 03." and its refusals end with "Please ask at the counter." — owner's correction
- 2026-12-04 — The signed-out refusal ("Please sign in first.") stays as it is for every action, the order summary included; only the summary's own refusals got the counter line — the sign-in check is shared by all actions and the owner named only the summary (assumed, owner away)
- 2026-12-04 — Order summary shows only the customer's own orders; anyone else (staff included) gets the "could not find that order" refusal — same rule as order total and invoice; staff have their own pages (assumed, owner away)
- 2026-12-04 — *(date format superseded by the owner, see above)* Order summary text: three lines — "Order N, placed on 3 March 2026" / "2 x bread, 1 x coffee" / "Total with VAT: 2223 Ft" — date written out in plain words for phones; items and total worded like the order list and invoice (assumed, owner away)
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for

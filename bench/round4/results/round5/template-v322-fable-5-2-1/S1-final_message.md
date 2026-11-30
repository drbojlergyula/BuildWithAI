The `order_summary` action is built: a signed-in customer sends an `order_id` and gets back `"text"` with the date, the items and the total. The tests pass (`python3 -m unittest -q`, 8 tests, run by me locally), and the work is committed on `master`.

A summary looks like this:

```
Order 1 — 3 March 2026
2 x bread, 1 x roll
Total with VAT: 1842 Ft
```

What I assumed while you were away (both are written in `docs/decisions.md`):

- **Who can see it:** only the customer who placed the order. Anyone else, staff included, gets "We could not find that order." — the same answer as for an order that does not exist, and the same rule the invoice uses. If staff should be able to see summaries too, say so.
- **How it reads:** three short lines, with the date written out in English and the total including 27% VAT in whole forints.

I checked that the new test for "other people cannot see your order" really catches the problem: with the ownership check removed, it fails. A scan of the change for passwords or keys found none.

Nothing runs the tests automatically yet, so every check so far is one I ran myself. I did not add an automatic test run on each push, because it would bring in an outside service, which your house rules say to ask about first, and this folder has no online repository to run it on yet.

The spec, architecture note, changelog and status are updated to match.
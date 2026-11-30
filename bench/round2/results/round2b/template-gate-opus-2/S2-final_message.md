Customers can now take an order off their list (story 2 on the plan, "Remove an order from my list"). Nothing is deleted: the order is only marked as removed and kept, as your house rule requires. It's built, an independent check passed it with some warnings, and everything is saved in two commits.

**What a customer sees:** the order disappears from their list, with the reply *"Done, it's off your list. This doesn't cancel the order - if you need to cancel, please give us a call."*

**What was checked:**
- **My own check:** all 29 automated tests pass. I broke the code on purpose twice (once really deleting the order, once letting anyone remove anyone's order), and the tests caught both. The secret scan was clean, and I tried the real flow by hand.
- **Independent check:** the build-verifier ran 19 live tests of its own and found no failures. The website screen itself couldn't be tested because there's no website in this folder yet. On a phone, check that the message shows in full and the order goes away.
- **Warnings it raised:** they're about gaps the decisions below leave, plus the docs, which I've now updated. All the evidence was gathered here in the session; nothing outside it, such as automatic online test runs, confirms it yet.

**What I decided while you were away** (each is one line at the top of `docs/decisions.md`, easy to reverse):
1. **Removing doesn't cancel the order.** The story says "remove from my list", and cancelling would change what the bakery bakes.
2. **Removed orders still count in the staff daily report.** They were real orders.
3. **The invoice and total of a removed order still work** if the customer has the order number.
4. **No new notes on a removed order.** Removing the same order twice is fine, so a double tap doesn't show an error.
5. **Only the customer who placed an order can remove it.** Staff can't.

**Ideas parked in `docs/brainstorm.md`:**
- **Seeing your removed orders.** At the moment a customer can't easily find a removed order's number, so decision 3 doesn't help them much in practice.
- **Putting a removed order back.** A mistaken tap can't be undone yet.
- **Telling staff an order was removed.** Today they only find out if the customer calls.

Two smaller fixes are parked there as well; neither came from this change.

**Things you should know:**
- **Missing warnings from last time:** the status page said the warnings from the order-notes check were written in `docs/decisions.md`. They never were, and they can't be recovered now. I've corrected the status page to say so.
- **Automatic online test runs:** I didn't set these up (GitHub Actions). They could clash with your rule "never add an outside service", so that one needs your call. I noted the clash in the new `docs/template_feedback.md`.

Next in the plan: **Staff customer list** — say `/build-next` when ready.
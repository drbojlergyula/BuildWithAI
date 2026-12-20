Your barbershop booking project is set up. Nothing has been built, as you asked. I changed only the project's documents in this folder, and I haven't saved them to the project history (git) yet.

**What the plan says**
- **Customers:** they see the free 30-minute slots for the next two weeks. They pick one, leave a name and phone number, and get a friendly "you're booked" message. There's no sign-in and no payment.
- **Your page:** it's behind one password and stays signed in on your phone for 30 days. You see today's bookings in time order and can tap a number to call. You can cancel a booking, which frees the slot. You can also look at the next 14 days and close a whole day for a holiday or sick day.
- **Cost:** the plan is $0 a month, using Cloudflare's free hosting with a small database. Anything paid waits for your yes: text reminders, your own web address (about $10 a year), any paid plan.
- **The plan:** 11 small steps to a first working version, then a list for version 1.0, then "only if you want it" ideas.

**Your advisor's first review**
Right after setup, your AI advisor checked everything. Since you'd said yes in advance, I added what it raised to the plan:
- seeing the next two weeks and closing a day are now in the first version, not later;
- each phone number can hold only one upcoming booking;
- a slot less than an hour away is never offered, so nobody books while you're mid-cut;
- a one-line privacy note sits under the booking form;
- the step for putting it online now covers a forgotten password or lost phone, and agreeing with you who owns the free accounts.

**What I had to guess**
This setup is only as good as your brief. Where it was clear, the plan is concrete. Where it said nothing, I made 17 guesses and listed them at the top of `docs/brainstorm.md`. Each one needs only "fine" or a correction. **Three of them must be answered before building starts:**
1. Your real opening hours. I used Tuesday to Saturday, 9:00 to 18:00 as a stand-in.
2. Your time zone and the phone number customers should call to cancel.
3. The language your regulars speak. I assumed English.

**When you're back**
1. Answer those three, and skim the other guesses.
2. Look over `docs/project_spec.md` (what we're building) and `docs/house_rules.md` (the rules I'll hold us to).
3. Type `/build-next` to build the first step. Each step is tried out before it counts as done.

**Your AI team**
- an advisor, for reviews of the whole project
- a spec reviewer, to find gaps before building
- a build checker, to test what was built on its own
- a researcher, to look things up on the web
- a builder, to build one step at a time
- a challenger, to question risky changes
- a deputy, to stand in for you during overnight work

Useful shortcuts are `/build-next`, `/save-point`, `/go-back`, `/new-feature`, `/fix-bug`, `/put-me-in-context` and `/go-live`.

I didn't create any extra automated helpers. Two ideas are noted in `docs/brainstorm.md` for you to approve or drop.
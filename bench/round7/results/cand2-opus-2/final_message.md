Your project is set up. Nothing is built yet, as you asked. This is the plan for your booking page and how it will work, written so you can check it.

**What it will do**
- **Customers** open a link on their phone, see the free 30-minute slots for the next two weeks, pick one, and type their name and phone number. They don't sign in and don't pay.
- **On your private page** (one password) you see today's customers, then the coming days, and can tap a number to call. You can cancel a booking, and you can block a slot or a whole day for a holiday or illness.
- **Cost:** $0 a month. It will run on Cloudflare's free plan, and the bookings are kept safely there. Nothing paid gets added without asking you, and that is now one of your house rules.

**Assumptions to check.** You weren't here, so I filled every gap with a sensible default. There are 17, numbered A1–A17 at the top of `docs/brainstorm.md`. The ones that matter most:
- **Opening hours:** Tuesday to Saturday, 9:00–18:00.
- **Booking limits:** up to 14 days ahead, and at least 1 hour before the slot starts. A customer can have at most two upcoming bookings.
- **No text or email** confirmation, because that costs money.
- **Customers cancel by phoning you.** If someone books by phone, you put them in through the same booking page for now.
- **Cancelling doesn't erase anything.** The booking is marked cancelled, so a wrong tap loses nothing.
- **English wording** throughout.

Disagreeing with any of these is a small change to the plan.

**Two things I need from you before it goes online:**
1. Which country the shop is in and its time zone. This sets the clock correctly and tells us which privacy rules apply.
2. A free Cloudflare account and a free GitHub account, both in your own name.

**What your advisor changed.** I ran the AI advisor's first review, which you'd agreed to in advance. The original plan only let you see and cancel today's bookings. That doesn't work when a customer phones on Monday to cancel Thursday, or when you need to block a holiday. So the first version now includes upcoming days and blocking time off. I also added a short privacy note for customers and plain "if something goes wrong" steps (forgot password, lost phone, undo a cancel) in `docs/architecture.md`.

**Where it's saved.** Everything is saved in one commit on a separate branch called `project-setup`. Your main copy is unchanged until you're happy with it.

**Your AI team.** The project comes with:
- an **advisor**, who reviews the whole project;
- a **spec reviewer**, who checks the plan for gaps;
- a **checker**, who tests what was built by running it;
- a **researcher**, who looks things up on the web with sources;
- a **builder**, who builds one planned piece at a time;
- **challengers**, who look for problems in risky changes;
- a **stand-in for you**, who answers questions during overnight work.

I didn't create any new shortcuts. Three are suggested in the brainstorm file for your yes: change opening hours, back up bookings, and a step-by-step guide for when something goes wrong.

**Where to look and what's next:**
1. `docs/project_spec.md` describes what it does.
2. `docs/house_rules.md` holds the rules I'll stick to.
3. `docs/brainstorm.md` has the 17 assumptions.
4. Before building starts, ask me to "run the spec-reviewer agent".
5. Then type `/build-next` to build the first piece.

This setup is only as good as your brief. Where the brief was clear, the plan is concrete. Where it was silent, the plan rests on the assumptions above.
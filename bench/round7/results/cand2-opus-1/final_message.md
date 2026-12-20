The project is set up: all the project documents and the plan are written, and nothing has been built. Because you weren't here to answer questions, every guess I made is written down as a numbered list (16 of them) at the top of `docs/brainstorm.md`. Each one takes about 30 seconds to confirm or correct.

**What the plan says**
- **What it is:** a booking page where customers pick a free haircut slot on their phone and leave a name and phone number. You get a private page behind one password. There are no payments and customers don't sign in.
- **Cost:** $0 a month. It runs on Cloudflare's free plan, with a small program and a database that keeps every booking. Two people can never book the same time.
- **First version: 10 steps.** The basics, working out the free times, customers seeing them and booking, your sign-in, today's list, looking at other days, cancelling, blocking a time or a day, and finally putting it online.
- **Version 1.0:** holidays, changing opening hours from your own page, adding a phone customer's name, removing old customer details (only with your yes), customers cancelling online if you want it, and an alert if the page stops working.
- **Later:** paid extras like reminder texts or your own web address. Each one needs your approval first.

**Guesses to check before building starts**
- **Opening hours:** I assumed Tuesday to Saturday, 9:00 to 18:00.
- **Haircut length:** every slot is 30 minutes.
- **How far ahead:** customers can book up to 14 days ahead.
- **Time zone:** I assumed UK time.
- **The shop's phone number:** it wasn't in your message, so a placeholder stands in until you give it.

The page won't go online until you've confirmed these.

**Two additions you didn't ask for**
I asked the advisor (one of the AI helpers in this project) to read through the plan, and it found two gaps. I added both to the first version:
- **Looking at other days.** With only today's list, you couldn't cancel Thursday's slot when a customer rings on Monday.
- **Blocking a time or a whole day.** Without this, phone and walk-in customers, or a sick day, would clash with online bookings.

I also made two smaller fixes from that review:
- Wrong-password attempts are now counted per visitor, so a stranger can't lock you out of your own page.
- The plan now has a short "if something goes wrong" section covering a forgotten password, lost bookings, and the page being down.

**What you'll need to do later**
- **Before building starts:** you need a free GitHub account, which holds the project and runs automatic checks on every change.
- **Before going online:** you need a free Cloudflare account and the password you want for your page.

These were my guesses, written in from your brief, and they are only as good as the brief. Your brief was clear, so the main features are solid; the details above are the guesses.

I haven't saved these changes to the project history yet (a "commit"). Type `/save-point` if you want to save this moment.

**Next steps:**
1. Read `docs/project_spec.md` and `docs/house_rules.md`, and check the guesses at the top of `docs/brainstorm.md`.
2. Ask me to "run the spec-reviewer agent" for a second look at the spec before building.
3. Type `/build-next` to build step 1.

Your project also comes with an AI team: an advisor, a spec reviewer, a tester who checks the work independently, a researcher, a builder, a challenger for risky changes, and a stand-in who makes decisions while you're away. Useful commands include `/build-next`, `/save-point`, `/go-back` (to undo), `/new-feature`, `/fix-bug` and `/go-live`.
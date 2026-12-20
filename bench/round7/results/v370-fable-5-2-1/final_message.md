Your project is set up: the documents and the plan are written, and nothing has been built. Nothing is committed to git yet, since you didn't ask for a save.

Because you were away, this setup is only as good as your brief. Everything the brief didn't say became a numbered assumption — 21 of them, at the top of `docs/brainstorm.md`.

## What I need from you
Four of the assumptions are things only you know, and they are worth correcting before the first build:

- **Opening hours (A1):** I guessed Tuesday–Friday 9:00–18:00, Saturday 9:00–14:00, closed Sunday and Monday, no lunch break.
- **Slot length (A2):** I assumed every haircut takes one 30-minute slot.
- **Shop name (A4):** the pages will say "the barbershop" until you tell me the name.
- **Time zone and country (A8):** not known; I assumed English wording.

## What was decided
- **The product:** customers pick a free slot up to 14 days ahead and leave a name and phone number. You sign in with one password, see today's list, and can cancel a slot.
- **Running cost:** $0 a month on Cloudflare's free plan, at a free `…workers.dev` web address. I did not look up the current free allowances, so the first story in the plan checks them before anything is built on it.
- **No messages:** no text or email reminders, because they cost money. When you cancel a slot, you phone the customer yourself.
- **One upcoming booking per phone number**, so nobody fills the day by mistake.
- **You will need to do one thing at go-live:** create the free hosting account and choose your password.

## The plan
The first version is 11 small stories, ending with going online. Version 1.0 has 4 more, and there is a short list of later ideas such as reminders and a custom web address.

I ran the advisor review on your behalf (your "yes"), and it changed the plan in three ways that go beyond your brief:

- **Other days:** your page opens on today, but you can step to other days. Otherwise you could not cancel a booking made for next week.
- **Time off:** you can close a slot or a whole day, so nobody books while the shop is shut.
- **Old bookings:** automatically removing bookings older than 90 days is only proposed. It waits for your yes, because the house rules say no erasing in bulk without asking.

The review also raised one point I left as planned: the downloadable safety copy of your bookings stays in version 1.0, after going online.

## Your AI team
- 🧭 **project-advisor** reviews the whole project and names blind spots.
- 🔍 **spec-reviewer** checks the spec for gaps before building.
- ✅ **build-verifier** independently tests what was built.
- 🌐 **research-analyst** looks things up on the web, with sources.
- 🔨 **builder** builds one packaged story.
- 🥊 **challenger** reviews risky changes, such as sign-in and people's data.
- 🌙 **owner-proxy** answers in your place during unattended work.

I created no new skills or team members; two candidates are noted as A19.

## Next steps
1. Read `docs/project_spec.md` and `docs/house_rules.md`. Rules marked "(owner)" are your words; the rest are my defaults.
2. Correct the four assumptions above, and any others that are wrong, by number.
3. Type `/build-next` when you are ready. It starts with the hosting check.

`/save-point` saves progress, `/new-feature` adds to the plan, and `/put-me-in-context` gives a briefing at any time.
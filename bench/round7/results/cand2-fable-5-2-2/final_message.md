Your project is set up: the documents and the plan are written, and nothing has been built. I saved it as a local save point on this computer (nothing was sent anywhere), since you said yes to anything I would ask.

Because there was no interview, the setup is only as good as your brief. Everything the brief did not say is a guess, and the 22 guesses are numbered at the top of `docs/brainstorm.md` for you to accept or correct.

## What I need from you

1. **Opening hours.** I put in a placeholder (Tuesday–Friday 9:00–18:00, Saturday 9:00–14:00). It is not a guess about your shop.
2. **Shop name, shop phone number and time zone.** The pages say "the barbershop" and "call the shop" until you tell me.
3. **How long a slot is.** I assumed 30 minutes.
4. **Ten minutes to create a free Cloudflare account** (the service that will host the page). Nobody else can do this step, and it is best done early.
5. **How long old bookings are kept.** For now nothing is ever erased; cancelling only marks a booking as cancelled.

Building can start without the first three; they are settings that must be right before customers see the page.

## What I decided for you

- **Hosting:** Cloudflare's free plan, with a free web address ending in `workers.dev`. If a limit is ever passed it shows an error; it does not send a bill.
- **Customers get an on-screen confirmation only.** Text messages and emails need an outside service that usually costs money.
- **Customers cannot cancel online.** They call you, and you cancel on your page.
- **Your page opens on today and has arrows to the coming days.** You asked only for today's list, but otherwise you could not cancel Thursday's booking when someone calls on Monday.
- **One phone or computer can make at most three bookings a day**, so nobody with the link can fill your calendar as a joke.
- **Changing opening hours later means asking the assistant.** There is no settings screen for you in the first version.

## Two things I did beyond the brief

- **A hosting fact-check.** I had the free plan's limits checked against Cloudflare's own documentation today. Two points could not be confirmed: whether sign-up asks for a payment card, and whether the free plan can store your password. Step 3 of the plan settles both; if a card is asked for, work stops and you are asked.
- **A first advisor review.** It caught the cancel-on-Monday gap, the weak flood limit and some missing sign-in details. Those fixes are already in the documents.

## The plan

The first version is eleven small steps in `docs/project_status.md`. You are needed at step 3 (the account) and step 11 (going online and choosing your password). Later versions hold closing a day for holidays, adding a booking for someone who phoned, and tidying old bookings.

The template's own leftover files, including a `PRIVACY.md` that is the template's and not your shop's, are still in the folder. Dealing with them is part of step 11.

## Your AI team

- **project-advisor**: reviews the whole project and says what to focus on next.
- **spec-reviewer**: checks the description of the product for gaps before building.
- **build-verifier**: runs what was built and proves it works — before launch, or whenever you ask.
- **research-analyst**: looks up outside facts, with sources.
- **builder**: builds one planned step at a time.
- **challenger**: reads risky changes (sign-in, people's details) and says what could go wrong.
- **owner-proxy**: answers in your place during unattended work, only from what your documents say.

## Next steps

1. Read `docs/project_spec.md` and `docs/house_rules.md` and check they match what you want.
2. Answer the five points above.
3. Type `/build-next` when you want the first step built.
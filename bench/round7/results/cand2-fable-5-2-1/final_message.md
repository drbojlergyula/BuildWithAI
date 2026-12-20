Your project is set up: the documents and the plan are written, and nothing has been built. Nothing is saved to git yet, because you didn't ask for a save point.

The setup is only as good as the brief. Where your brief was clear, the documents are firm. Everything it did not say is a guess, and there are 17 of them, numbered at the top of `docs/brainstorm.md`.

## What I assumed that matters most

- **Opening hours:** Tuesday to Saturday, 9:00 to 18:00. This is a pure guess.
- **Haircut length:** 30 minutes, one kind of appointment.
- **Booking:** up to 14 days ahead; customers phone you to cancel, and you cancel the slot on your page.
- **Hosting:** Cloudflare's free plan, at 0 per month. I did not re-check the free limits today; confirming them is the first step of the first story.
- **Shop details:** I don't know the shop's name or town, so the pages are in English and say "Book a haircut" for now.

## What only you can do

- **Open two free accounts:** GitHub (keeps the code and runs an automatic check) and Cloudflare (puts the page online).
- **Choose your password** when it goes online.

## The plan

The first working version is nine small stories, from a skeleton that runs through booking, your sign-in, the day's list and cancelling, to putting it online. Version 1.0 and later ideas follow in `docs/project_status.md`.

## Your AI team

- **project-advisor** reviews the whole project and names blind spots.
- **spec-reviewer** checks the spec for gaps before building.
- **build-verifier** runs what was built and proves it works.
- **research-analyst** looks up outside facts, with sources.
- **builder** builds one packaged story.
- **challenger** reads risky changes for what could go wrong.
- **owner-proxy** answers in your place during unattended work.

## The advisor's first review

I ran the advisor on the finished documents and took up four of its points:

- Your list can now step to other days, not only today, since customers book two weeks ahead.
- The pause after wrong passwords applies per device, so a stranger cannot lock you out.
- The check of the hosting limits moved from the last story to the first.
- The limit of 2 upcoming bookings per phone number became its own story.

I left the advisor's other points alone; these two matter most and are yours to decide:

- **Blocking off time:** you cannot block a holiday or enter a walk-in until version 1.0. Until then you would book those slots yourself from the booking page. Say the word and it moves into the first version.
- **Prank bookings:** someone typing different phone numbers could fill your slots. I judged this acceptable for thirty regulars; a short code only regulars know is the next step if it is ever needed.

The advisor also pointed out that I had marked a few house rules as your words when they were my inference; those are now marked "(assumed)".

## Next steps

1. Read `docs/project_spec.md` and `docs/house_rules.md`, then go through the 17 assumptions and say "fine" or what to change.
2. Say `/save-point` to save this setup.
3. Say `/build-next` when you want the first story built.
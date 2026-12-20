I've set up the project. All the documents and the plan are written for your booking page, and nothing has been built yet.

**What I wrote:**
- **What it does** (`docs/project_spec.md`):
  - **For customers:** they open a link, pick a free haircut time, type a name and phone number, and see a "You're booked!" message.
  - **For you:** you type one password, see today's list, look at any of the next 14 days, cancel a booking, or close a whole day.
  - **Not included:** payments, customer accounts, text messages and e-mails, since those would cost money.
- **How it will run** (`docs/architecture.md`): on Cloudflare's free plan, so it should cost €0 a month for about thirty regulars. The database itself won't accept two bookings for the same time, so your one chair can't be double-booked.
- **Your rules** (`docs/house_rules.md`): no paid service without asking you, no sign-in for customers, names and numbers kept behind your password, plain friendly wording, and phone screens first.
- **The plan** (`docs/project_status.md`), in three steps:
  - **First version, 10 steps:** customers can book, you can see the list and cancel, you can close a day, and it goes online.
  - **Version 1.0:** blocking part of a day, changing your opening hours from your page, clearing out old customer details automatically, and a backup.
  - **Ideas for later:** customers cancelling online, reminders, more kinds of service.
- `docs/decisions.md` has one line per choice and why, the README now describes your booking page, and I updated the short project description the assistants read first.

**An advisor review found gaps, and I fixed them in the plan.** Customers who phone to cancel a later day had no way to be dealt with, you couldn't close a day when sick, and the privacy note came too late. These are now in the first version. I also limited each phone number to 2 upcoming bookings.

**Please check my 18 guesses, at the top of `docs/brainstorm.md`.** Your message didn't cover these, so I picked sensible defaults:
- open Tuesday to Saturday, 9:00–18:00, with a lunch break from 13:00 to 13:30
- 30-minute haircuts, bookable up to 14 days ahead and until 1 hour before
- customers cancel by phoning you
- names and phone numbers deleted 60 days after the appointment

Changing any of them is one sentence, for example "change A3 to 45 minutes". **Three must be confirmed before it goes online:** your town (for the time zone), the language of the pages, and your opening hours and lunch break.

Since there was no conversation, these documents are only as complete as your message. Where it said nothing, they rest on my guesses, and the numbered list shows exactly which ones.

When it goes online, you'll need two free accounts, Cloudflare and GitHub, and I'll guide you through both. I didn't save these changes in git, because you didn't ask me to.

**Next steps:**
1. Read `docs/project_spec.md` and the list of guesses.
2. Ask me to "run the spec-reviewer agent" for a second check of the spec.
3. Type `/build-next` to build the first step.

**Your AI team:** an advisor, a spec reviewer, a QA checker, a researcher, a builder, a challenger who reviews risky changes, and a deputy who answers in your place when work runs overnight.

**Useful commands:** `/build-next`, `/save-point` and `/go-back` (save and rewind), `/new-feature`, `/fix-bug`, `/put-me-in-context`, and `/go-live` before you share the link. There's also `/night-shift`, for work done while you're away.
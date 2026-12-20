Your project is set up and nothing has been built yet, as you asked. Everything is saved on a separate copy of the project called `setup/barbershop-plan`, so the original template is untouched.

**What I wrote**
- **What we're building** (`docs/project_spec.md`): a page where customers pick a free haircut slot and leave a name and phone number. Your private page, behind one password, shows today's list and lets you cancel a slot. There are no payments and no customer sign-in.
- **Your rules** (`docs/house_rules.md`): $0 a month is the goal, and nothing paid without asking you. Wording is plain and friendly, it works on a phone first, and one slot only ever holds one customer.
- **How it's built** (`docs/architecture.md`): it runs on Cloudflare's free plan. That costs $0 a month for a shop your size, the page never "goes to sleep", and bookings are kept in a proper database.
- **The plan** (`docs/project_status.md`):
  - **First version, 11 steps:** booking, the free-slot list, your password page, today's list, cancelling, blocking off time, seeing other days, and finally putting it online for free.
  - **Later:** adding a booking yourself for someone who phoned, changing your hours from your page, and a link for customers to cancel their own booking.
  - **Paid extras, only if you say so:** text-message reminders and your own web address.

**What I decided for you.** The setup is only as good as your brief. Where the brief didn't say, I guessed and numbered each guess (A1–A16, at the top of `docs/brainstorm.md`). The ones that matter most:
- **A1:** open Tuesday to Saturday, 9:00–18:00.
- **A2:** 30 minutes per haircut.
- **A3:** customers can book up to 14 days ahead, and no later than 1 hour before.
- **A9:** the wording is in English.
- **A10:** the time zone is London for now. It must be set to yours before launch.

Each one takes seconds to change: just say "change A1 to …". The hours, slot length, booking window and time zone all live in one settings file, so they only need checking before the site goes online.

**Advisor review.** I had the project advisor read everything, and it found six gaps. Since your answer to a yes was yes, I fixed them all in the plan:
- Blocking off a day off or holiday is now in the first version, so customers can't book when you're away.
- So are arrows to see tomorrow's list, so you can phone those customers ahead.
- Booking now has simple spam protection, for example at most 2 upcoming bookings per phone number.
- Customers get a free "Add to my calendar" button after booking.
- The booking form has one sentence saying their name and number are only used for the booking.
- Phone numbers on your page can be tapped to call.
- Before launch, I'll try restoring the bookings from a backup once, so we know it works if something is ever lost.

**Your AI team.** The project comes with a small AI team. An advisor reviews the whole project. A spec reviewer looks for gaps before anything is built. A builder builds one step at a time, and a tester checks it actually works. A challenger looks for what could go wrong on risky changes, a researcher looks things up on the web, and a deputy decides in your place during unattended night work. I didn't add any new tools; two ideas, a recipe for changing opening hours and a weekly check, are noted in `docs/brainstorm.md` for you to decide.

**Next steps**
1. Skim the A1–A16 list and correct anything that's wrong.
2. Type `/build-next` to build the first step. Each step is checked by running it before it counts as done.
Your project is set up. Nothing is built yet, as you asked. I wrote all the project documents and the plan from your message. Two AI reviewers then checked the plan, and I made their changes.

**What it will be**
- **Booking page:** a customer picks a free haircut time, types a name and phone number, and sees "That time's yours — see you then!" Two people can never get the same time, even if they tap at the same moment.
- **Your page:** behind one password. It shows today's list, and any other day in the next two weeks. Next to each booking is the customer's name and a phone number you can tap to call. You can cancel a booking, close a time (lunch, errands) or close a whole day (holiday, sick day). A cancelled booking is kept in the records, never deleted.
- **Cost:** $0 a month. It runs on Cloudflare's free plan, which as far as I know needs no card; that gets checked before go-live. Nothing that costs money gets added without your yes. That's in your house rules, along with no payments and no customer sign-in.

**The plan**
- **First version, 8 steps:** basics, free times, booking page, spam limits, your password, the day's list, cancel and close, then go live.
- **Version 1.0:** you change your own opening hours, an "add to my calendar" button for customers, automatic clearing of old bookings (only with your yes), and a backup you can download.
- **Later ideas:** customers cancelling online, and text reminders (those cost money, so only with your yes).

**What the reviewers changed**
- Your link will get passed around, so one phone number can hold only one upcoming booking. There's also a hidden trap that blocks automated spam.
- Your password must be at least 12 characters (three words is fine). After 5 wrong tries, sign-in waits 15 minutes.
- Seeing other days and closing whole days moved into the first version.
- Nothing goes live until you've confirmed your real opening hours and time zone.

**Please review (about 2 minutes)**
I filled every gap with a sensible default; the full list of 18 is at the top of `docs/brainstorm.md`. The ones most likely to need correcting:
- **A1, your hours:** for now Tuesday–Saturday, 9:00–18:00, 30-minute haircuts. These are made up and only placeholders.
- **A7, your time zone:** set to London for now, just as a placeholder.
- **A2 and A3:** customers can book up to 14 days ahead, and no later than 1 hour before the time.
- **A10, language:** the pages are in English because your message was.

To change any of them, just say something like "A1 is wrong, we're open Monday to Friday 10 to 7."

Everything is saved in git on a new branch called `project-setup`; I didn't change your main branch.

**Your team:** an advisor, a spec reviewer, a tester who checks what gets built, a researcher, a builder, a reviewer for risky changes, and a stand-in for you when work runs overnight.

**Next:** fix any assumptions that are wrong, then type `/build-next` to build step 1. Going live (step 8) needs you there: you'll open a free Cloudflare account in your own name and pick the password.
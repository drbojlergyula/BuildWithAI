Your project is set up. Nothing is built yet, as you asked. I wrote all the project documents and the plan, and nothing was saved to git: you haven't asked me to commit, so you can look everything over first.

**What it will be:** customers see your free haircut slots on their phone, pick one, and leave their name and phone number. They don't sign in and nothing is paid. Your own page has one password. It shows today's list and the days ahead, and lets you cancel a slot or close a whole day. It runs on Cloudflare's free plan, so it should cost $0 a month. Cloudflare is a company that hosts small websites. When it goes online you'll need to make a free account there, and that step is yours. No paid service gets added without asking you.

**The plan**
- **First version (7 steps):**
  1. A basic working version of the site, with automatic checks.
  2. Show the free slots.
  3. Booking a slot, where the same slot can never go to two people.
  4. Your password sign-in.
  5. Today's list, with the days ahead.
  6. Cancelling a slot.
  7. Closing a day.
- **Version 1.0:** putting it online, a backup, and a privacy note.
- **Later:** customers changing their own bookings, and reminder texts. Texts cost money, so you'd be asked first.

**An adviser checked the plan, and I made four changes:**
- You can now see, cancel and close days ahead in the first version. Customers book two weeks ahead, so a today-only list would leave you stuck on a sick day.
- If anything goes wrong, customers see "please phone the shop" instead of an error.
- I added plans for backups and for resetting your password.
- **Deleting old bookings after 90 days is on hold until you say yes.** Your blanket "yes" covered planning it, but deleting data can't be undone and goes against your own rule of "never delete bookings". So I won't build it without a clear yes from you.

**Things I need from you (all listed at the top of `docs/brainstorm.md`, numbered 1–17):**
- Your real opening hours and city. For now I used Tuesday–Saturday, 9:00–18:00, Budapest time.
- The shop phone number. Customers phone it to cancel, so the confirmation message shows it.
- Your country. If you're in the EU, privacy law covers customers' names and phone numbers.
- The other guesses: English wording, 30-minute haircuts, booking up to 14 days ahead, and no booking less than an hour before.

The site can't go online until the first three are filled in.

**Your helpers:** an adviser, a plan checker, a tester who runs what's built, a researcher, a builder, a reviewer for risky changes, and a stand-in who works for you overnight. I didn't create any new shortcut commands, because only you can ask for those. One idea, a "change opening hours" command, is written down for you to approve.

**Next steps:** read `docs/project_spec.md` and `docs/house_rules.md`, and answer the numbered questions. Then type `/build-next` to build step 1.

A setup without talking to you can only be as good as the brief you gave. Wherever the brief didn't say, the documents hold a numbered guess for you to confirm or change.
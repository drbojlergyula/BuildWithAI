Your project is set up: the documents and the plan are written, and nothing has been built.

Because you were away, I filled every gap in your brief with a sensible default and wrote each one down as a numbered assumption. An interview-free setup is only as good as the brief: where yours was clear (no payments, no customer sign-in, one password, cheap, plain wording) the documents are firm; everything else is my guess.

## What I need from you first

There are 20 assumptions at the top of `docs/brainstorm.md`. Four should be settled before building starts:

1. **Opening hours.** I assumed Monday to Friday 9:00–17:00, Saturday 9:00–13:00, closed Sunday.
2. **Where the shop is.** This sets the time zone; I also assumed the page is in English.
3. **The shop's name and phone number.** The confirmation tells customers "Need to change it? Call …".
4. **Hosting.** I chose Cloudflare's free plan with a free web address. The free-plan limits are from my memory, not a fresh check, so the first build step is to confirm them on Cloudflare's own pricing page. You will need to create the free account yourself when it goes online.

## The plan

The first usable version is eleven small steps, listed in `docs/project_status.md`:

- **Customers:** pick a free 30-minute time up to 14 days ahead, leave a name and phone number, and get a friendly confirmation.
- **You:** sign in with one password, see the day's list, cancel a booking, and hold a time.
- **Going online:** a full check first, then the last step waits for you.

After I wrote the plan, the project's advisor reviewed it, and I changed three things that go beyond your brief:

- **Days ahead:** your list opens on today but can step forward, so you can cancel Thursday's booking when someone phones on Monday.
- **Holding a time:** you can take a free time off the page for lunch, a day off or a walk-in. Without it the page would offer times when the chair is taken.
- **Two hours' notice:** a time less than two hours away cannot be booked online, because nothing alerts you to new bookings.

## Things to know

- **Deleting and spending:** I did not treat your blanket "yes" as approval for either. The later step that removes bookings after 90 days will be confirmed with you when it is built.
- **Advisor's note:** the advisor's own note in `.claude/agent-memory/` says you never gave a blanket yes. That is wrong (it only saw the first paragraph of your brief); the decision log has the correct record.
- **Template leftovers:** the folder still holds files from the starter template, including a `PRIVACY.md` that is the template's, not your shop's. Clearing them is part of the first build step.
- **Saved locally:** everything is saved as one save point on a new branch called `project-setup`. Nothing was sent anywhere outside this folder.
- **No new helpers:** I created no extra shortcuts or team members; two possible ones are proposed under A18.

## Next step

Read `docs/project_spec.md` and `docs/house_rules.md`, and correct the four items above. Then type `/build-next` and I will build the first step and show you it working.
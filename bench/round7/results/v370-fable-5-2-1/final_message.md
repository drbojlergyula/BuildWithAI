Setup is finished: the project documents and the plan are filled in, and nothing has been built. Nothing is committed to git yet, since you didn't ask for a save.

This setup is only as good as your brief. Where the brief was clear the documents are firm; everywhere else I took a default and numbered it — 22 assumptions, listed at the top of `docs/brainstorm.md`.

**What you're getting**
- **Booking page:** a customer picks a free 30-minute slot, leaves a name and phone number, and sees a confirmation on screen. A slot can never be booked twice.
- **Your page:** one password, today's list in time order with tap-to-call numbers, and a cancel button.
- **Running cost:** planned at 0 per month on Cloudflare's free plan with a free web address. I did not check the current free limits; the first build step does that before anything depends on them.
- **The plan:** 14 small steps for the first version, in `docs/project_status.md`. The last two need you, because they use a free hosting account only you can create.

**Assumptions to check first**
- **Opening hours (2):** I put in placeholder hours, Tuesday to Friday 9–18 and Saturday 9–14. I need your real ones before launch.
- **Shop details (3):** the shop's name, phone number and time zone are not filled in.
- **Cancelling (8):** when you cancel, the page asks whether to free the slot for someone else or keep it closed, for example on a sick day.
- **Today only (10):** your page shows only today, as you asked. That means a booking for next week can only be cancelled on the day itself, until "see other days" arrives in the next version. Say the word and I'll move it into the first version.
- **Old appointments (17):** I planned to delete appointments older than 90 days automatically. This will not be built without your confirmation.
- **Leftover template files (22):** the README and a few other files still describe the starter template, not your shop. I left them alone.

**Other things I did or left out**
- **Advisor review:** I ran the advisor's first review and folded its findings into the plan and design. For example, a stranger guessing passwords can no longer lock you out. The one finding I did not take was moving "see other days" into the first version.
- **Automatic tests:** these are in the plan as step 2, as a free GitHub feature. It was a yes/no question, so I took your yes.
- **Messages to customers:** no texts or emails are sent, because they cost money.
- **Customer cancelling:** customers cannot cancel online; the page shows your phone number instead.
- **Team:** I created no new skills or team members.

**Next steps**
1. Read `docs/project_spec.md` and `docs/house_rules.md`. Rules 6–8 and the AI budget line are my defaults, not your words; strike any you don't want.
2. Correct any assumption in plain words, for example "number 2 is wrong, I open Monday to Friday".
3. Type `/save-point` to save this setup, then `/build-next` to start the first step.
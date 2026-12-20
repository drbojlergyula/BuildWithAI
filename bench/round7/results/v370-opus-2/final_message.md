Your project is set up. Every planning document is filled in and nothing has been built, as you asked.

**What it will be**
- **Booking page:** a customer sees the free haircut times for the next two weeks, taps one, leaves their name and phone number, and gets a friendly confirmation with your shop's phone number.
- **Your private page:** behind one password. It shows today's bookings first, then the coming days. You can cancel a booking, and that time becomes free again.
- **Running cost:** it's planned to cost $0 a month on a free hosting plan (Cloudflare). Nothing paid gets added without asking you. A free plan only stays free within its limits, so those limits will be checked again before it goes online.

**One thing I changed from your brief.** After writing the plan I had the project advisor review it. It found real problems, so I added these to the first version:
- **The coming days, not just today:** without this, you couldn't cancel Saturday's booking until Saturday.
- **Close a day or block hours:** for a day off, a holiday or lunch. Otherwise customers could book those times.
- **"Let them know" buttons:** after you cancel, Text and Call buttons open your own phone, so nobody turns up to a closed door.
- **Smaller protections:** wrong passwords get slowed down, each phone number can hold at most two upcoming bookings, and customers get an "Add to my calendar" button.

The first version is now 10 small steps, and the last step puts it online.

**Please check my guesses.** You weren't here, so I filled 17 gaps with sensible defaults. They're listed at the top of `docs/brainstorm.md`, and each takes seconds to change. The ones most likely to be wrong:
- **Opening hours:** I guessed Tuesday to Saturday, 9:00–18:00, with **no lunch break**.
- **Haircut length:** 30 minutes each.
- **How customers cancel:** they call or text you. Your page doesn't send any messages itself, because text messages cost money.
- **Language:** English.
- **Hosting may store bookings:** one of your rules says customers' names and numbers are never shared with an outside service. I made an exception for the hosting company, because it has to store the bookings. Please confirm that's OK.

A setup done without talking to you is only as good as the brief. Where you were specific, the plan is concrete; everywhere else it rests on those 17 guesses.

**Saved:** everything is saved as a save point (a git commit) on a new branch called `project-setup`, so it can always be brought back. I didn't create any new commands for you; a couple of ideas are noted in the brainstorm file for you to decide on.

**What to read first**
1. `docs/project_spec.md`: what's being built.
2. `docs/house_rules.md`: the rules I'll hold us both to.
3. The 17 guesses at the top of `docs/brainstorm.md`.

**Next steps**
- **Before building:** ask me to "run the spec-reviewer". It checks the plan for gaps while they're still cheap to fix on paper.
- **To start building:** type `/build-next`.

**Your AI team:**
- An advisor, who reviews the whole project.
- A spec reviewer, who checks the plan.
- A QA checker, who tests what was built.
- A researcher.
- A builder.
- A challenger, who reviews risky changes such as the password page.
- A deputy, who answers questions in your place during unattended work.

**Useful commands:**
- `/build-next`: build the next step.
- `/save-point` and `/go-back`: save, or rewind.
- `/new-feature`: add something to the plan.
- `/fix-bug`: when something is broken.
- `/go-live`: before putting it online.
# Project Status

<!-- Completed phases get ONE summary line — full detail lives in docs/changelog.md.
     Statusline contract: the active phase heading carries "(IN PROGRESS)". -->

**Last Updated:** December 20, 2026 — project set up; nothing built yet
**Project Start:** December 2026

**Last independent check:** none yet (nothing built)

**Waiting for the owner:** the assumptions at the top of `docs/brainstorm.md` — above all A1 (opening hours), A2 (slot length) and A8 (shop name, time zone).

---

## Completed phases

- ✅ **Setup** (20 Dec 2026): project documents and plan written from the owner's brief, without an interview

---

## Current Phase

### MVP — the regulars can book, the owner can see and cancel (NOT STARTED)

Each story is one thing that can be built and proven in a single sitting. Build them in order with `/build-next`.

| # | Story | Done when | Status |
|---|---|---|---|
| 1 | **Check the free hosting before building on it.** Today's limits of the free plan: how many visits, how much storage, what backups it gives, whether a card is needed | The numbers are written in `decisions.md` with their source and date; a clear go, or a different host chosen | Not started |
| 2 | **Foundations.** The empty project runs on this computer; one first test; automatic test runs on every push | `npm test` passes and fails when it should; the automatic run is green | Not started |
| 3 | **Bookings are stored safely.** The bookings table, with the rule that one slot can be booked only once | A test books a slot, tries to book it again and is refused — including two attempts at the same moment | Not started |
| 4 | **Free slots for a day.** Opening hours, slot length and the 14-day window in one settings file; the server lists the free slots of a day | Tests: closed days give no slots; booked and already-started slots are left out; days outside the window are refused | Not started |
| 5 | **A customer can book.** The booking page: pick a day, pick a slot, name and phone number, confirmation; friendly messages for a taken slot and for missing details | Booked by hand on a phone-sized screen, start to finish; the tests cover each message | Not started |
| 6 | **The owner can sign in.** One password, kept as a secret; stay signed in; sign out; repeated wrong guesses are slowed down | Tests: no password → no list, wrong password → no list, right password → in; nothing about customers is reachable without signing in | Not started |
| 7 | **Today's list.** The owner's page shows today's bookings in time order, with tap-to-call numbers and a friendly "nobody booked yet" | Shown by hand with a few bookings and with none; yesterday's and tomorrow's bookings do not appear | Not started |
| 8 | **The owner can cancel.** A cancel button with an "are you sure?" step; the slot becomes free again | Test: cancel → gone from the list → bookable again on the booking page; cannot be done without signing in | Not started |
| 9 | **The owner can look at other days.** "Tomorrow" and "next day / previous day" on the owner's page, with the same cancel button *(added after the advisor review — A11)* | Test: a booking for next week is shown on its day and can be cancelled there | Not started |
| 10 | **Wording and phone pass.** Every sentence read for plain, friendly tone; the privacy sentence; both pages checked at phone width | Every message a customer or the owner can see is listed and read; no jargon left | Not started |
| 11 | **Bookings can be brought back.** Using what story 1 found: prove on a practice copy that a lost or damaged database can be restored | A written, tried recipe: wipe the practice copy, restore it, the bookings are back | Not started |
| 12 | **Go-live check.** The `/go-live` check with the independent verifier, and a step-by-step guide for the owner written in plain words | Verdict "fit for the regulars", and the guide exists | Not started |
| 13 | **Go live — with the owner.** The owner creates the free hosting account and chooses the password; the assistant, sitting with the owner, puts the pages online from the owner's computer | A real booking made on the live address and seen on the owner's page | Not started |

Every story from 2 to 9 touches stored data, sign-in or the project's set-up files, so they get the extra safety checks automatically. Story 13 needs the owner in person, and so does any later change that has to be put online (for example new opening hours, until the owner can change them alone in v1.0).

---

## Next

### v1.0 — comfortable for everyday use (NOT STARTED)

- The owner can close a slot or a whole day (holiday, day off)
- A customer can cancel their own booking from a private link shown at confirmation
- An "add to my calendar" button on the confirmation, so the customer keeps a record of the time
- Protection against fake bookings (a limit per phone number, a simple trap for automatic form-fillers) — before the link is shared beyond the regulars
- A ready-made "sorry, I have to cancel" message the owner can send from their own phone
- Old bookings tidied away after an agreed number of days *(needs the owner's yes — see brainstorm)*
- The owner can change opening hours without help

### v2.0+ — only if the shop wants it (NOT STARTED)

- Automatic reminders by text message or email *(costs money — owner's yes)*
- A custom web address *(costs money — owner's yes)*
- Different services with different lengths (beard trim, cut and beard)
- Regular standing appointments ("every fourth Friday at 10")
- A waiting list for a full day

# Project Status

**Last Updated:** 2026-12-20 — project set up, nothing built yet
**Project Start:** 2026-12-20

Sizing rule: one story = one outcome that can be built and proven in a single sitting.

---

## Completed phases

*(none yet)*

---

## Current Phase

### 🚀 MVP — customers can book, the barber runs the day (IN PROGRESS)
**Status:** Not Started

1. ⬜ **Skeleton and proof command** — empty app runs locally, shows a "Hello from the shop" page; `npm test` runs one passing test; a small CI workflow runs `npm test` on every push.
2. ⬜ **Free times** — from the opening-hours settings and the shop's time zone, work out the bookable 30-minute times for the next 14 days, leaving out past, too-soon (under 2 hours away, A-14) and already-taken ones. Tests cover closed days, end of day, today, and the clock-change days.
3. ⬜ **Book a time** — booking page lists free times by day; customer picks one, enters name and phone, sees a confirmation ("take a screenshot so you don't forget"). Saved; that time disappears for others; missing name or bad phone gets a friendly "please fix". Also: a hidden spam trap, at most 2 bookings per phone number per day, and a one-line privacy note on the form.
4. ⬜ **No double booking** — two bookings for the same time are refused by the database itself; the second person sees "Sorry, that time was just taken — please pick another" (test sends two at once).
5. ⬜ **Owner password** — `/owner` asks for the one password; right password lets the barber in and keeps them signed in; wrong password is refused and slowed down after repeated tries; sign-out works. *(load-bearing: sign-in)*
6. ⬜ **The day's list** — after signing in, the barber sees today's bookings in time order with name and tap-to-call phone, and can step to the previous or next day; an empty day says so kindly.
7. ⬜ **Cancel a booking** — on any day, the barber cancels a booking after an "Are you sure?" step; it is marked cancelled and the time is free again on the booking page.
8. ⬜ **Owner adds a booking or closes time** — the barber adds a booking for someone who phoned or walked in (name, phone optional), or marks one time or a whole day "Closed"; those times are no longer offered online. Uses the same double-booking protection.
9. ⬜ **Put it online** — deploy to Cloudflare's free plan on a free web address, set the password as a secret, check it from a phone, and write a short "how to restore the bookings" recipe (Cloudflare's built-in restore; note how far back the free plan goes). *Needs the owner: a free Cloudflare account, the password, and a "fine" on assumptions A-1–A-5, A-8, A-12, A-14 before the link is shared.*

---

## Next: Version 1.0 — comfortable for daily use (Not Started)

- ⬜ Week view — the owner sees the whole week at a glance; close a date range (holiday) in one step
- ⬜ Weekly check — the site is up and far from the free-plan limits
- ⬜ Change opening hours from the owner page (instead of the settings file)
- ⬜ Old bookings cleared automatically after a set time *(owner approves the period first — house rule)*
- ⬜ Polish pass — friendly error pages everywhere, large text, checked on a small phone
- ⬜ Go-live check (`/go-live`) before sharing the link with all regulars

## Later: Version 2.0+ (Not Started)

- Customer can cancel or move their own booking (with a private link on the confirmation)
- Reminders by text or email — *costs money; owner must say yes first*
- Different services and lengths (e.g. haircut + beard)
- A one-tap "add to my calendar" on the confirmation
- Simple counts: bookings per week, no-shows

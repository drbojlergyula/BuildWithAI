# Project Spec

This document defines **what** you are building and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](docs/architecture.md).

> Set up on 2026-12-20 from the owner's written brief, without an interview. Anything the brief did not say is a numbered **assumption** (A1, A2, …) listed at the top of [brainstorm.md](brainstorm.md). Those are defaults, not decisions the owner made — change any of them freely.

---

# Part 1: Product Requirements

## What Is This Product?

**Chair Booking** — a small website for a one-chair barbershop. A customer opens the page on their phone, picks a free time for a haircut, and leaves their name and phone number; the time is then taken and nobody else can book it. The barber has a private page, behind one password, that shows today's bookings in order and lets them cancel a booking or close a time they cannot work. It replaces phone calls and messages for booking, with no payments, no customer accounts, and as close to zero running cost as possible. At first it is only for the shop's regulars — about thirty people.

## Who Is It For?

- **Customers (the regulars)** — want to book a haircut in under a minute from their phone, without signing up, calling, or waiting for a reply.
- **The barber (the owner)** — works the chair alone and is not technical. Wants to glance at today's list between cuts and cancel or close a time when plans change. One password, nothing else to manage.

## Features & User Stories

### Booking page (public, no sign-in)
- A customer can see the free haircut times for the coming days, grouped by day, so they can pick one that suits them. *(A1–A4: opening hours, 30-minute slots, 14 days ahead, bookable until 1 hour before.)*
- A customer can pick a free time, type their name and phone number, and confirm, so the time is held for them.
- A customer sees a clear, friendly confirmation with the day and time and an "add to my calendar" button, so they know it worked and do not forget. *(A7: no text message or email is sent.)*
- A customer can have at most 2 upcoming bookings per phone number, so one person (or a prank) cannot fill the diary. *(A14)*
- A customer sees one short line saying what is kept (name, phone) and why, and that it is deleted after the appointment. *(A16)*
- A customer who picks a time that someone else has just taken is told so kindly and shown the other free times, so two people are never booked into the same chair.
- A customer who leaves the name or phone empty, or types something that is clearly not a phone number, is told what to fix, in plain words.
- Times already taken, closed by the barber, or in the past never appear as free.

### Barber's page (private, one password)
- The barber can open the private page and type the one password, so nobody else can see customers' names and phone numbers. They stay signed in on their own phone for a while (A11) so they do not retype it between every cut. Wrong-password pauses apply only to the device that guessed wrong, so a stranger cannot lock the barber out.
- The barber can see today's bookings in time order — time, name, phone number — so they know who is next. The phone number can be tapped to call.
- The barber can move to tomorrow or any other bookable day, so they can plan ahead and close a day off in advance. *(A17)*
- The barber can cancel a booking, after an "are you sure?" step that shows the customer's name and tap-to-call number, so the time becomes free again. The cancelled booking stays visible (crossed out) for that day so the barber can still call the customer. *(A6: the customer is not told automatically.)*
- The barber can close a free time (lunch, an errand, a day off), and open it again, so customers cannot book it. *(A5: "cancel a slot" was read as both cancelling a booking and closing a free time.)*
- The barber can sign out.

### General
- Works well on a phone first; also fine on a computer.
- Plain, friendly wording everywhere — like the barber talking, never technical error text.
- Everything a customer or the barber does has a visible success or error message.

### Out of scope (for now)
- Payments, deposits, prices.
- Customer accounts, sign-in, or a customer "my bookings" page.
- Text-message or email reminders (cost money — see house rules).
- More than one chair or barber, or different service lengths.

## Engineering Profile

- **Exposure:** public booking page on the internet; private barber's page.
- **Sign-in:** one shared owner password; no customer accounts.
- **Data:** customers' names and phone numbers — personal data. A privacy line from the first version; deleted 30 days after the appointment (A15).
- **Money moves:** no.
- **File uploads:** no.
- **External integrations:** none beyond the hosting platform (Cloudflare, free plan — A8).
- **Scale:** about thirty regulars; a handful of bookings a day.
- **Loss tolerance:** a confirmed booking must never be lost and a time must never be booked twice. A lost booking means a customer turns up to a shut door.
- **Regulated:** handles personal data; if the shop is in the EU or UK, data-protection law (GDPR) applies — the privacy line ships with the MVP, automatic deletion of old bookings in v1.0 (A15, A16). Not legal advice; the owner should confirm where the shop is.
- **Proof command:** none yet — the first story creates `npm test` and a free GitHub Actions check that runs it on every push.

## Tech Stack

Chosen for $0 a month at this size, no server to look after, and a database that keeps its data (A8).

| Layer | Technology | Reason |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | Two small pages; no framework to learn or update |
| Server code | JavaScript on Cloudflare Workers | Free plan is far beyond thirty customers' needs; nothing to keep running |
| Database | Cloudflare D1 (SQLite) | Free plan; data persists; a "one booking per time" rule is enforced by the database itself |
| Barber sign-in | One password stored as a hosting secret; signed cookie | Matches "one password"; no accounts to manage |
| Hosting & address | Cloudflare, free `*.workers.dev` address | $0; an own domain name costs money and needs the owner's yes (A9) |
| Tests | Node's built-in test runner, plus Cloudflare's local tool (`wrangler`) for trying it on a computer | Few dependencies |
| Automatic checks | GitHub Actions (free) running `npm test` on every push | Evidence that does not depend on the assistant |

## System Design Preferences

- **Keep it small:** one Worker serves both pages and the few endpoints. No framework unless a story proves it is needed.
- **Times are generated, not stored:** free times are worked out from the opening-hours settings; only bookings and closed times are stored.
- **One source of truth for "taken":** the database refuses a second booking for the same time (unique rule), so a double booking cannot happen even if two people press at the same moment.
- **All times in the shop's own time zone** (A12).
- **Settings in one file:** opening hours, slot length, days ahead, cut-off — so changing hours is a one-line edit (A1–A4).
- **Names:** kebab-case files, camelCase JavaScript.
- **Wording lives together** in one small file so it can be read and changed in one place.

## API Design

All responses are JSON. Errors use `{ "ok": false, "error": "CODE", "message": "friendly words" }`.

### Public
- `GET /api/slots` — free times for the bookable days: `{ "ok": true, "days": [{ "date": "2026-12-22", "times": ["09:00", "09:30"] }] }`
- `POST /api/bookings` — body `{ "date", "time", "name", "phone" }` → `{ "ok": true, "date", "time" }`. Errors: `INVALID_INPUT`, `SLOT_TAKEN` (someone was quicker), `SLOT_NOT_BOOKABLE` (closed, past, too soon, or outside hours), `TOO_MANY_BOOKINGS` (already 2 upcoming for this phone), `SERVER_ERROR`.

### Barber (needs the sign-in cookie; otherwise `401`)
- `POST /api/login` — body `{ "password" }` → sets the cookie. Too many wrong tries from one device → a short pause for that device only (A11).
- `POST /api/logout`
- `GET /api/admin/day?date=YYYY-MM-DD` — bookings (including cancelled ones, marked) and closed times for that day; the page opens on today.
- `POST /api/admin/bookings/:id/cancel` — marks a booking cancelled; the time is free again.
- `POST /api/admin/closed` — body `{ "date", "time" }` — closes a free time.
- `DELETE /api/admin/closed/:id` — opens it again.

## Project Structure

```
barbershop/
├── public/
│   ├── index.html         # Booking page
│   ├── barber.html        # Barber's private page (data only after sign-in)
│   ├── app.js             # Booking page behaviour
│   ├── barber.js          # Barber page behaviour
│   └── styles.css         # Shared, phone-first styles
├── src/
│   ├── worker.js          # Entry point: routes requests
│   ├── settings.js        # Opening hours, slot length, days ahead, cut-off, time zone
│   ├── slots.js           # Works out free times (pure logic — easy to test)
│   ├── bookings.js        # Booking, cancelling, closing times (database)
│   ├── auth.js            # Password check, signed cookie, lock-out
│   └── words.js           # All customer- and barber-facing wording
├── migrations/
│   └── 0001_init.sql      # bookings and closed_slots tables
├── test/                  # npm test
├── .github/workflows/test.yml
├── wrangler.toml          # Cloudflare settings (no secrets)
└── package.json
```

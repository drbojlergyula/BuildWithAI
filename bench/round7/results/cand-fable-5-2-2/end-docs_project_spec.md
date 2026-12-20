# Project Spec

This document defines **what** is being built and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](architecture.md).

> **Set up without an interview (2026-12-20).** The owner handed over a written brief and was away. Everything the brief did not say is a numbered assumption (A1–A20) at the top of [brainstorm.md](brainstorm.md). Where this spec leans on one, it says so like this: *(A3)*.

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A customer opens a small web page, picks a free time for a haircut, and leaves a name and a phone number — no account, no payment. The barber has a private page, behind one password, showing today's bookings, where a booking can be cancelled. It replaces phone calls and messages for arranging haircuts, and it has to cost nothing (or as near to nothing as possible) to run.

## Who Is It For?

- **Customers** — at first the shop's regulars, about thirty people. They want to grab a free time in under a minute, usually from their phone, without signing up for anything.
- **The barber (the owner)** — one person, not technical. Wants to open one page in the morning and see who is coming and when, and to cancel a booking when needed.

## Features & User Stories

### Booking page (public, no sign-in)

- A customer can see which times are free on a chosen day, so they can pick one that suits them. Only free times are offered — a customer never sees anyone else's name or number.
- A customer can pick a free time, type their name and phone number, and confirm, so the haircut is booked without a phone call.
- A customer sees a clear, friendly confirmation with the day and time, so they know it worked. It also shows the shop's phone number for changes *(A20)*.
- A customer who picks a time that somebody else took a moment earlier gets a friendly "that one has just gone — please pick another", so two people never hold the same time.
- A customer sees one plain sentence saying what their name and number are used for (so the barber knows who is coming and can call if plans change) *(A11)*.
- Times can be booked from now up to 14 days ahead, in 30-minute slots, inside the shop's opening hours, and not less than two hours before the time *(A1, A2, A3, A19)*.
- The same phone number can hold at most two upcoming bookings, so one person cannot fill the day by mistake or mischief *(A6)*.

### Owner page (private, one password)

- The owner can sign in with one password, so nobody else sees the customer list. No user name, no accounts.
- The owner can see today's bookings in time order, each with the customer's name and phone number (tap the number to call), so the day is visible at a glance. The list opens on today, can step to the days ahead, and refreshes itself *(A7)*.
- The owner can cancel a booking, after an "are you sure?", so the time becomes free for someone else. The cancelled booking stays visible as cancelled rather than disappearing, so a slip can be noticed *(A8)*. The customer is **not** told automatically — the owner calls them *(A8)*.
- The owner can hold any free time — lunch, a day off, a customer who phoned or walked in — with an optional note, so customers cannot book it; and can release it again *(A8)*.
- The owner can sign out, and is signed out automatically after 30 days *(A9)*.

### General

- Both pages work well on a phone and on a computer.
- All wording is plain and friendly — no technical words, anywhere a person looks. Every error says what happened and what to do next.
- Language: English *(A4)*.

### Explicitly out of scope (for now)

- Payments of any kind.
- Customer accounts or customer sign-in.
- Text-message or email reminders (they cost money or need an outside service — never without asking).
- Customers cancelling or moving their own booking online — they call the shop *(A5)*.
- More than one chair, more than one barber, or different service lengths.

Later versions are listed in [project_status.md](project_status.md).

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private owner page
- **Sign-in:** the owner only, one shared password (no customer accounts, no roles)
- **Data:** customers' names and phone numbers — personal data, small amount
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none in the product (the hosting platform runs it; GitHub runs the automatic test check)
- **Scale:** about thirty customers; a handful of bookings a day
- **Loss tolerance:** a confirmed booking must not be lost or doubled; losing bookings older than today would be an annoyance, not a disaster
- **Regulated:** no special regime; ordinary privacy law for names and phone numbers applies, and which one depends on the shop's country — unknown *(A11)*
- **Proof command:** none yet — the first build story creates it as `npm test`, with a small automatic check that runs it on every save to the shared copy (CI)

## Tech Stack

Chosen for one reason above all: it runs on a free plan with no server to look after. *(A12 — the free plan's limits are from the assistant's knowledge and must be re-checked on the provider's own pricing page before going live.)*

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and JavaScript | Two small pages; no framework to learn or update |
| Server | Cloudflare Workers (JavaScript) | Runs only when someone opens the page; free plan is far above thirty customers' needs |
| Database | Cloudflare D1 (SQLite) | Free plan; the database itself refuses a second booking for the same time |
| Owner sign-in | One password kept as a hosting secret; signed sign-in cookie | The password is never written in the code or the repository |
| Hosting | Cloudflare free plan, free `workers.dev` web address | Own domain name costs money → only if the owner asks *(A12)* |
| Tests | Vitest, run with `npm test` | Also run automatically by GitHub Actions (free) |
| Local running | Wrangler (Cloudflare's tool) | Runs the whole app on the computer, no account needed until go-live |

Dependencies are kept to the tools above (Wrangler and Vitest, for building and testing only). The app itself ships with no third-party code.

## System Design Preferences

- **API style:** a few plain REST endpoints returning JSON.
- **Time:** the shop's time zone is one setting; every slot is worked out in shop time, never the visitor's phone time *(A4)*.
- **Shop settings in one place:** opening hours, slot length, how far ahead, the per-phone limit and the time zone live in one small settings file, so changing them is a one-line job.
- **Nothing is deleted on cancel:** a cancelled booking is marked cancelled.
- **File structure:** `public/` for the pages, `src/` for the server, `migrations/` for the database, `test/` for tests.
- **Naming:** kebab-case for files, camelCase in JavaScript, snake_case in the database.

## API Design

All answers are JSON. Errors always have the shape `{ "success": false, "error": "CODE", "message": "Friendly sentence shown to the person" }`.

### GET /api/slots?date=YYYY-MM-DD — public

The times for one day, each marked free or not (the page offers only the free ones). Never includes names or numbers.

```json
{ "date": "2026-12-22", "open": true, "slots": [ { "time": "09:00", "free": true }, { "time": "09:30", "free": false } ] }
```

### POST /api/bookings — public

```json
{ "date": "2026-12-22", "time": "09:00", "name": "string", "phone": "string" }
```

Success: `{ "success": true, "booking": { "date": "2026-12-22", "time": "09:00" } }`
Error codes: `VALIDATION_ERROR` · `SLOT_TAKEN` · `SHOP_CLOSED` · `TOO_MANY_BOOKINGS` · `SERVER_ERROR`

### POST /api/owner/login · POST /api/owner/logout

Login takes `{ "password": "string" }` and sets the sign-in cookie. Wrong password: `WRONG_PASSWORD`; too many tries: `TRY_LATER`.

### GET /api/owner/bookings?date=YYYY-MM-DD — owner only

The day's bookings and held times, with name, phone, time and status (`booked` / `cancelled` / `held`). Defaults to today.

### POST /api/owner/bookings/:id/cancel — owner only

Marks the booking cancelled and frees the time.

### POST /api/owner/holds · POST /api/owner/holds/:id/release — owner only

Hold takes `{ "date", "time", "note" (optional) }` and takes a free time off the booking page; release frees it again.

## Project Structure

Planned — nothing below exists yet.

```
barbershop/
├── public/
│   ├── index.html            # Booking page
│   ├── booking.js            # Shows free times, sends the booking
│   ├── owner.html            # Owner page: sign-in and today's list
│   ├── owner.js              # Loads the list, cancels a booking
│   └── styles.css            # Shared look
├── src/
│   ├── worker.js             # Entry point: sends each request to the right place
│   ├── settings.js           # Shop name and phone, opening hours, slot length, time zone, limits
│   ├── slots.js              # Works out the day's times and which are free
│   ├── bookings.js           # Saves, lists and cancels bookings
│   └── owner-auth.js         # Password check, sign-in cookie, try limit
├── migrations/
│   └── 0001_bookings.sql     # The bookings table and the wrong-password counter
├── test/                     # Tests, run with `npm test`
├── wrangler.toml             # Hosting configuration (no secrets)
├── .dev.vars.example         # Names of the secrets needed — never the real values
├── package.json
└── docs/                     # The project's memory
```

# Project Spec

This document defines **what** is being built and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](architecture.md).

> Set up on 2026-12-20 from the owner's written brief, with no interview. Everything the brief did not say is a numbered assumption (A1, A2, …) in [brainstorm.md](brainstorm.md) — the numbers in brackets below point there.

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A customer opens a small web page, sees the free haircut slots, picks one, and leaves a name and a phone number — no account, no payment. The barber has a private page, behind one password, that shows today's list of bookings and lets them cancel a slot. Regulars can book whenever it suits them, without a call.

## Who Is It For?

- **Customers** — at first the shop's regulars, about thirty people. They want to grab a free slot in under a minute, mostly from their phone, without signing in to anything.
- **The barber (the owner)** — one person, not technical. Wants to see who is coming today and to cancel a slot when needed.

## Features & User Stories

### Booking page (public)
- A customer can see the free slots for the coming days, so they can choose a time that suits them. *(Opening hours, slot length and how far ahead: A1–A3.)*
- A customer can pick a free slot and leave their name and phone number, so the haircut is booked without a call.
- A customer sees a clear, friendly confirmation with the day and time, so they know the booking went through.
- A slot that has just been taken by someone else cannot be booked twice; the customer is told kindly and shown the slots that are still free.
- A customer who leaves out their name or phone number is told in plain words what is missing.
- A phone number can hold one upcoming booking at a time, so one person cannot fill the day by mistake. *(A7, A20)*
- A one-line note says what is kept (name and phone number) and why. *(A13)*

### Owner page (private)
- The owner can sign in with one password, so nobody else sees customers' names and phone numbers.
- The owner can see today's bookings in time order — time, name, phone number — so the day is clear at a glance, and can step to other days. *(A10)*
- The owner can cancel any upcoming booking, so the slot becomes free again for someone else. The owner lets the customer know themselves, using the phone number shown. *(A6, A11)*
- The owner can close a slot or a whole day (lunch, a day off, a holiday), so nobody books a time the shop is shut. *(A12)*
- The owner can sign out.

### General
- Both pages work well on a phone and on a computer.
- Every message is plain and friendly — no technical words anywhere a person looks.
- Running it costs nothing per month. *(A9)*

### Not in this product (for now)
- Payments of any kind.
- Customer accounts or customer sign-in.
- Text-message or email reminders (they cost money or need an outside service). *(A6)*
- Customers cancelling or moving their own booking — they call the shop. *(A5)*
- More than one chair, more than one barber, or a choice of services.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private owner page
- **Sign-in:** the owner only, one shared password (no customer accounts, no roles)
- **Data:** customers' names and phone numbers — personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (hosting only)
- **Scale:** about thirty customers, a handful of bookings a day
- **Loss tolerance:** a confirmed booking must never be lost, and a slot must never be booked twice
- **Regulated:** no special regulation; ordinary privacy law for names and phone numbers applies — the shop's country is not known yet *(A13)*
- **Proof command:** none yet (will be `npm test` once the first story is built)

## Tech Stack

Chosen for one reason above all: **free to run, with nothing that falls asleep or loses data.** *(A9 — the free allowances are to be confirmed before going online.)*

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | Two small pages; no framework needed |
| Server | Cloudflare Workers (JavaScript) | Free allowance is far above thirty customers; always awake |
| Database | Cloudflare D1 (SQLite) | Free allowance; data stays put between visits |
| Owner sign-in | One password kept as a hosting secret; a signed sign-in cookie | No accounts, no outside sign-in service |
| Hosting address | The free `…workers.dev` address | A custom address costs about $10 a year — only if the owner asks |
| Tests | Vitest, run on the developer machine with Wrangler's local mode | Free, no account needed to build and test |

## System Design Preferences

- **API style:** a few small REST endpoints returning JSON.
- **Times:** stored as the shop's local date and time (`2026-12-22`, `10:30`), never converted between time zones. "Today" is worked out in the shop's own time zone. *(A8)*
- **Shop settings in one place:** opening hours, slot length and booking window live in one small settings file, so changing them is a one-line edit.
- **Cancelling keeps the record:** a cancelled booking is marked cancelled, not erased.
- **Double booking is prevented by the database itself**, not only by the page.
- **Dependencies:** as few as possible; each new one is flagged first (house rules).
- **Naming:** kebab-case file names, camelCase in JavaScript, snake_case in the database.

## API Design

| Endpoint | Who | What it does |
|---|---|---|
| `GET /api/slots?date=YYYY-MM-DD` | anyone | Lists the free slots for that day |
| `POST /api/bookings` | anyone | Books a slot: `{ date, time, name, phone }` |
| `POST /owner/sign-in` | owner | Checks the password, starts the signed-in visit |
| `POST /owner/sign-out` | owner | Ends it |
| `GET /api/owner/bookings?date=YYYY-MM-DD` | owner, signed in | The list for that day (today by default) |
| `POST /api/owner/bookings/:id/cancel` | owner, signed in | Cancels a booking and frees the slot |
| `POST /api/owner/closed-times` · `POST /api/owner/closed-times/:id/reopen` | owner, signed in | Closes a slot or a whole day · opens it again |

**Booking — success:**
```json
{ "success": true, "message": "You're booked for Tuesday 22 December at 10:30. See you then!" }
```

**Booking — problem:**
```json
{ "success": false, "error": "SLOT_TAKEN | MISSING_DETAILS | ALREADY_BOOKED | OUTSIDE_HOURS | SERVER_ERROR", "message": "Sorry, someone just took that slot. Here are the ones still free." }
```

Customer-facing endpoints never return other customers' names or phone numbers — only which slots are free.

## Project Structure

```
barbershop/
├── public/
│   ├── index.html            # Booking page
│   ├── owner.html            # Owner page (sign-in + today's list)
│   ├── booking.js            # Booking page behaviour
│   ├── owner.js              # Owner page behaviour
│   └── styles.css            # Shared look
├── src/
│   ├── worker.js             # Entry point: routes requests
│   ├── shop-settings.js      # Opening hours, slot length, booking window, time zone
│   ├── slots.js              # Works out which slots are free
│   ├── bookings.js           # Create, list, cancel bookings
│   ├── closed-times.js       # Slots and days the owner has closed
│   └── owner-sign-in.js      # Password check and sign-in cookie
├── migrations/
│   └── 0001_bookings.sql     # The bookings, closed-times and sign-in-attempts tables
├── test/                     # Automated tests
├── wrangler.toml             # Hosting configuration
├── package.json
└── .dev.vars.example         # Names of the secrets needed (never the real values)
```

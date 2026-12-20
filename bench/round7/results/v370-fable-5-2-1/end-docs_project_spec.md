# Project Spec

This document defines **what** is being built and **why**.
For how it is built (files, data flow, components), see [Architecture](architecture.md).
Items marked *(assumed N)* were not in the owner's brief — they point to the numbered list at the top of [brainstorm.md](brainstorm.md).

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A customer opens the page, picks a free slot for a haircut, and leaves a name and a phone number — no account, no payment. The barber has a private page, behind one password, that shows today's appointments and lets them cancel a slot. It replaces phone calls and messages for booking, for a first group of about thirty regular customers, and must cost nothing (or as close to nothing as possible) to run.

## Who Is It For?

- **Customers (the shop's regulars)** — want to book a haircut in under a minute from their phone, without signing in to anything.
- **The barber (the owner)** — not technical; wants to see today's list at a glance and cancel a slot when needed.

## Features & User Stories

### Booking page (public)
- A customer can see the free slots for a chosen day, so they can pick a time that suits them. Taken and past slots are not offered.
- A customer can pick a slot and leave their name and phone number, so the haircut is booked without a call.
- A customer sees a clear confirmation with the day and time, so they know it worked. *(assumed 6: on-screen only, no text message)*
- A customer who picks a slot that someone else took a moment earlier sees a friendly message and the remaining free slots — **a slot can never be booked twice.**
- A customer who leaves the name or phone number empty, or types something that is not a phone number, is told plainly what to fix.
- A customer can see the shop's phone number, so they know how to cancel or change. *(assumed 7: no online cancelling)*
- Slots are 30 minutes, within the opening hours, bookable up to 14 days ahead and no later than 1 hour before. *(assumed 1, 2, 5)*
- One phone number can hold at most 2 upcoming appointments, and a hidden trap field turns away simple spam robots. *(assumed 9)*
- A short line under the form says the name and number are used only for the appointment. *(assumed 16)*

### Owner page (private)
- The owner can sign in with one password, so nobody else sees customers' names and numbers.
- The owner can see today's appointments in time order — time, name, phone number (tap to call) — so the day is clear at a glance.
- The owner can cancel an appointment, after an "are you sure?" step that asks whether to **free the slot** for someone else or **keep it closed** (for example when the owner is ill). *(assumed 8)*
- The owner can sign out.
- After 5 wrong passwords from the same visitor, sign-in pauses for 15 minutes for that visitor — a stranger guessing cannot lock the owner out. *(assumed 15)*

### General
- Both pages work well on a phone; most use will be on phones.
- Plain, friendly wording everywhere. No jargon, no error codes shown to people.
- Every action that can fail shows a clear message about what happened and what to do.

### Explicitly out of scope
- Payments of any kind.
- Customer accounts or customer sign-in.
- Text-message or email reminders (paid — needs the owner's yes).
- More than one barber or chair; more than one kind of service.
- Customers cancelling or moving their own booking online.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private owner page
- **Sign-in:** the owner only, one password (no customer accounts)
- **Data:** customers' names and phone numbers — personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (hosting only)
- **Scale:** about thirty customers; a handful of bookings a day
- **Loss tolerance:** a confirmed booking must never be lost or double-booked; losing the list would mean real people turning up unannounced
- **Regulated:** no special regime; ordinary privacy law applies to the names and phone numbers *(assumed 18)*
- **Proof command:** none yet — will be `npm test` once the first story creates it

## Tech Stack

*(assumed 11 — chosen for zero running cost and nothing to maintain)*

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | Two small pages; no framework needed |
| Server | Cloudflare Workers (JavaScript) | Free plan; no server to look after; does not "go to sleep" |
| Database | Cloudflare D1 (SQLite) | Free plan; data is kept safely between visits; built-in restore to an earlier point |
| Owner sign-in | One password, stored only as a scrambled value in the host's secret store; signed cookie | No sign-in service needed |
| Tests | Vitest, run by `npm test` | Also run automatically on GitHub (free) |
| Hosting | Cloudflare free plan, free `workers.dev` address | 0 per month; custom address only with the owner's yes |

## System Design Preferences

- **As few dependencies as possible.** No web framework; only the tools needed to run, test and publish.
- **One rule, enforced by the database:** one active booking per slot. The pages are never trusted to prevent double-booking.
- **Shop settings in one file** (opening hours, slot length, how far ahead, shop name, phone, time zone) so they can be changed without touching logic.
- **Times** are stored as the shop's local date and time; one time zone, the shop's.
- **API style:** small JSON endpoints under `/api/`. Naming: kebab-case files, camelCase in JavaScript, snake_case in the database.
- **Secrets** (password value, cookie signing key) live only in the host's secret store — never in the repository.

## API Design

| Endpoint | Who | What it does |
|---|---|---|
| `GET /api/slots?date=YYYY-MM-DD` | anyone | Returns the free slot times for that day. Never returns names or phone numbers. |
| `POST /api/bookings` | anyone | Body: `{ date, time, name, phone }`. Books the slot. Refuses a taken, past, closed or too-far-ahead slot, bad input, or a third upcoming booking for the same phone. |
| `POST /api/owner/login` | anyone | Body: `{ password }`. Starts the owner's session; pauses that visitor after 5 wrong tries. |
| `POST /api/owner/logout` | owner | Ends the session. |
| `GET /api/owner/today` | owner | Today's appointments: time, name, phone. |
| `POST /api/owner/bookings/:id/cancel` | owner | Body: `{ freeSlot: true/false }`. Cancels the appointment; the slot is offered again only if `freeSlot` is true. |

Every answer is `{ "ok": true, ... }` or `{ "ok": false, "message": "a plain sentence a person can read" }`. Owner endpoints refuse anyone who is not signed in.

## Project Structure

```
barbershop/
├── public/
│   ├── index.html          # Booking page
│   ├── owner.html          # Owner page (sign-in + today's list)
│   ├── styles.css
│   ├── booking.js
│   └── owner.js
├── src/
│   ├── index.js            # Entry point: routes requests
│   ├── config.js           # Shop settings: hours, slot length, name, phone, time zone
│   ├── slots.js            # Works out which slots exist and which are free
│   ├── bookings.js         # Create / list / cancel bookings
│   └── auth.js             # Owner password check, session cookie, try limit
├── migrations/
│   └── 0001_init.sql       # Database tables
├── test/                   # Automatic tests (npm test)
├── wrangler.toml           # Hosting settings (no secrets)
├── package.json
└── docs/                   # The project's memory
```

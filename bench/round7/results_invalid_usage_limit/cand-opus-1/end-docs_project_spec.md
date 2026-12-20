# Project Spec

This document defines **what** you are building and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](docs/architecture.md).

> Written on 2026-12-13 from the owner's written brief, with no interview. Every point the brief did not settle is a numbered assumption (**A1**, **A2**, …) listed at the top of `docs/brainstorm.md`. Change any of them by saying so.

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A regular customer opens a link on their phone, sees which haircut times are still free, picks one, and leaves their name and phone number. Nobody has to call the shop and nobody has to make an account. The barber has a private page, behind one password, that shows today's bookings, and can cancel a booking there so the time becomes free again. It takes no payments and costs nothing to run.

## Who Is It For?

- **Customers (regulars)**: about thirty people at first. They get the link from the barber. They want to book a haircut in under a minute on their phone, without signing up for anything.
- **The barber (owner)**: one person, not technical. He wants to see at a glance who is coming today and to cancel a booking when plans change.

## Features & User Stories

### Booking (customer page)
- A customer can see the free haircut times for the next 14 days (A3), grouped by day, so they can pick one that suits them.
- Times that are already booked, in the past or outside opening hours are not shown, so a customer can only pick a time that really is free.
- A customer can pick a free time, type their name and phone number, and confirm, so the time is held for them.
- A customer sees a clear confirmation with the day and time of their haircut, so they know it worked and can screenshot it.
- If two people try to book the same time, only the first one gets it. The second sees a friendly message and is asked to pick another time, so the chair is never booked twice.
- If something is missing or goes wrong (empty name, phone number too short, no connection), the customer sees a plain, friendly message saying what to do.

### The barber's page (private)
- The barber can open his page and enter one password, so nobody else sees customers' names and numbers.
- The barber can see today's bookings in time order, with each customer's name and phone number. Tapping the number starts a call.
- The barber can cancel a booking after confirming it, so the time shows up as free again on the customer page.
- The barber can log out, and he stays logged in on his own phone for a while (A10) so he does not have to type the password every time.

### General
- Works well on a phone first, and on a computer too.
- Plain, friendly wording everywhere. No technical words on any page.
- All customer-facing wording sits in one place so it can be changed (or translated) easily (A2).

### Explicitly not included
- Payments of any kind.
- Customer accounts or customer sign-in.
- Text or email reminders (they cost money per message, so they are parked for later and need the owner's yes).
- More than one chair, more than one barber, or different service lengths.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page (link shared with regulars, but reachable by anyone who has it); private barber's page
- **Sign-in:** the owner only, one shared password; customers never sign in
- **Data:** customers' names and phone numbers (personal data)
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none; hosting only (Cloudflare free plan, A1)
- **Scale:** about thirty customers, a handful of bookings a day
- **Loss tolerance:** a confirmed booking must never be lost or double-booked; a short outage is acceptable
- **Regulated:** no special regime; ordinary data-protection rules for names and phone numbers apply (A12)
- **Proof command:** `npm test` (to be set up in the first story); none yet

## Tech Stack

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | No framework, small and fast on a phone |
| Server | Cloudflare Workers (JavaScript) | Free plan; no server to look after; always on |
| Database | Cloudflare D1 (SQLite) | Free plan; one small table of bookings |
| Barber's login | One password kept as a Cloudflare secret; signed session cookie | No user accounts needed |
| Tests | Node's built-in test runner (`node --test`) plus Wrangler's local mode | `npm test` is the proof command |
| Tooling | Wrangler (Cloudflare's command-line tool), as a development dependency only | The only dependency planned |
| Hosting | Cloudflare free plan, free `*.workers.dev` address | $0 a month; own domain optional later (A1) |

## System Design Preferences

- **Keep it tiny:** no framework, no build step, as few dependencies as possible.
- **Settings in one file:** opening hours, slot length, days ahead, time zone and the shop's name live in `src/settings.js`.
- **Wording in one file:** every word a customer or the barber reads lives in `src/wording.js`.
- **Times:** stored as the shop's local date plus start time (e.g. `2026-12-15`, `10:30`); the server works out "now" in the shop's time zone (A9).
- **No double booking:** the database refuses a second booking for the same date and time that is not cancelled.
- **Cancel, not delete:** a cancelled booking is marked cancelled and kept; removing old records automatically is a v1.0 story (A11).
- **Naming:** kebab-case files, camelCase JavaScript.

## API Design

### GET /api/slots
Free times for the next 14 days.

**Response:** `{ "days": [ { "date": "2026-12-15", "label": "Tuesday 15 December", "times": ["09:00", "09:30"] } ] }`

### POST /api/bookings
Books one free time.

**Request:** `{ "date": "2026-12-15", "time": "10:30", "name": "string", "phone": "string" }`

**Success:** `{ "ok": true, "date": "2026-12-15", "time": "10:30", "message": "You're booked! See you Tuesday 15 December at 10:30." }`

**Error:** `{ "ok": false, "error": "TAKEN | INVALID | CLOSED | SERVER", "message": "Friendly words saying what to do" }`

### Barber's page (password protected)
- `GET /barber` — the login form, or today's list when logged in
- `POST /barber/login` — checks the password, sets the session cookie
- `POST /barber/logout` — ends the session
- `POST /barber/bookings/:id/cancel` — cancels one booking

## Project Structure

```
barbershop/
├── public/
│   ├── index.html          # Customer booking page
│   ├── booking.js          # Loads free times, sends the booking
│   └── styles.css          # Shared styles, phone first
├── src/
│   ├── worker.js           # Entry point: routes requests
│   ├── slots.js            # Works out free times (pure logic, unit tested)
│   ├── bookings.js         # Create / list / cancel bookings in D1
│   ├── barber.js           # Login, session cookie, barber's page
│   ├── settings.js         # Opening hours, slot length, time zone, days ahead
│   └── wording.js          # Every user-facing sentence
├── migrations/
│   └── 0001_bookings.sql   # The bookings table
├── test/                   # node --test files
├── wrangler.toml           # Cloudflare settings (no secrets)
├── package.json
└── .dev.vars.example       # Shows the local password variable (real one never committed)
```

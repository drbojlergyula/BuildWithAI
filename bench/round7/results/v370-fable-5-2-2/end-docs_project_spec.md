# Project Spec

This document defines **what** is being built and **why**.
For how it is built (files, data flow, components), see [Architecture](architecture.md).

> **Set up without an interview (2026-12-20).** The owner wrote one brief and was away. Everything the brief did not say is a numbered assumption at the top of [brainstorm.md](brainstorm.md) — marked here as *(A1)*, *(A2)*, … Each one is a thirty-second "yes" or "no, change it".

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A customer opens the page on their phone, picks a free slot for a haircut, leaves a name and a phone number, and is done — no account, no payment. The barber has a private page, behind one password, that shows today's bookings and lets them cancel one. It replaces phone calls and messages for making appointments, and it must cost as close to nothing as possible to run.

## Who Is It For?

- **Customers** — at first the shop's regulars, about thirty people. They want to book a haircut in under a minute, on a phone, without signing up for anything.
- **The barber (owner)** — one person, not technical. Wants to see today's list at a glance, between haircuts, and cancel a booking when needed.

## Features & User Stories

### Booking page (public)
- A customer can see which slots are free on a chosen day, so they can pick a time that suits them.
- A customer can book a free slot by leaving a name and a phone number, so they do not have to call the shop.
- A customer sees a clear confirmation with the day and time after booking, so they know it worked.
- A customer who picks a slot someone else has just taken sees a friendly message and the remaining free slots, so two people never end up with the same time.
- A customer who leaves the name or phone number empty, or types something that is not a phone number, is told plainly what to fix.

### Owner page (private)
- The owner can sign in with one password, so nobody else sees customers' names and phone numbers.
- The owner can see today's bookings in time order — time, name, phone number — so they know who is coming.
- The owner can step to tomorrow and other days, so a booking can be seen and cancelled ahead of time *(A11)*.
- The owner can tap a phone number to call the customer.
- The owner can cancel a booking, after a "are you sure?" step, so the slot becomes free again for someone else.
- The owner can sign out.

### General
- Works well on a phone first; also fine on a computer.
- Plain, friendly wording everywhere. No jargon, no error codes.
- Every page shows something sensible when things go wrong ("Sorry, that did not work — please try again").

### Booking rules *(all assumed — see the brainstorm)*
- Opening hours: Tuesday to Saturday, 9:00–17:00; closed Sunday and Monday *(A1)*. Kept in one settings file so they are easy to change.
- A haircut slot is 30 minutes *(A2)*.
- Customers can book from now up to 14 days ahead; a slot that has already started cannot be booked *(A3)*.
- One booking takes one slot. Customers cannot cancel or change online — they call the shop *(A4)*.
- When the owner cancels, nothing is sent automatically; the owner calls the customer *(A5)*.
- A cancelled booking is kept as "cancelled", not erased *(A6)*.

### Explicitly out of scope
- Payments, deposits, prices.
- Customer accounts or sign-in.
- Text-message or email reminders (they cost money or need an outside service — see house rules).
- More than one chair, more than one barber, different kinds of service.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private owner page
- **Sign-in:** the owner only, one shared password; no customer accounts
- **Data:** customers' names and phone numbers — personal data, small amounts
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (only the hosting itself)
- **Scale:** about thirty customers; a handful of bookings a day
- **Loss tolerance:** a confirmed booking must not disappear, and one slot must never be given to two people. Losing a few days of *past* bookings would be an annoyance, not a disaster.
- **Regulated:** no special regime. Names and phone numbers fall under ordinary privacy law, which depends on the country the shop is in *(A9)*.
- **Proof command:** none yet — story 2 of the plan creates it (planned: `npm test`)

## Tech Stack

| Layer | Technology | Why |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | Two small pages; nothing heavier is needed, and it loads fast on a phone |
| Server | One small Cloudflare Worker (JavaScript) | Runs on Cloudflare's free plan; nothing to keep switched on or maintained *(A7)* |
| Database | Cloudflare D1 (a small SQL database) | Included in the same free plan; bookings survive restarts |
| Owner sign-in | One password, kept as a hosting secret and never in the code; a signed sign-in cookie | The simplest thing that keeps the list private |
| Hosting | Cloudflare free plan, on the free `…workers.dev` address | No monthly bill. A custom address (e.g. `yourshop.com`) costs money, so it waits for the owner's yes |
| Tests | Vitest, run with `npm test` | One command proves the booking rules still hold |

The "free plan" claim is from general knowledge, not checked today. The first build story confirms the current limits before anything is built on them *(A7)*.

## System Design Preferences

- **Keep it tiny.** A handful of server files, two pages, one table of bookings (plus, if the host needs it, a small one that counts wrong password tries). No framework.
- **As few dependencies as possible** — only the hosting's own tools and the test runner, all used during building only, none in what customers load. Each one is named in `decisions.md` when it is added.
- **The database enforces "one slot, one booking"**, not just the page — so two people tapping at the same moment cannot both win.
- **Times are the shop's local clock time**, stored as a day (`2026-12-22`) and a time (`09:30`). The shop's time zone is one setting *(A8)*.
- **Settings in one place:** opening hours, slot length, how far ahead to book, time zone, shop name.
- **Naming:** kebab-case file names, camelCase in JavaScript, snake_case in the database.
- **Wording lives in the pages**, written like a friendly local shop.

## API Design

| Address | Who | What it does |
|---|---|---|
| `GET /` | anyone | The booking page |
| `GET /api/slots?day=2026-12-22` | anyone | The free slots for that day. Never reveals who booked the taken ones |
| `POST /api/bookings` | anyone | Books a slot: `{ day, time, name, phone }` |
| `GET /owner/login` · `POST /owner/login` | anyone | The password page · checks the password |
| `GET /owner` · `GET /owner?day=2026-12-23` | owner | Today's list · another day's list |
| `POST /owner/bookings/:id/cancel` | owner | Cancels one booking |
| `POST /owner/logout` | owner | Signs out |

**Booking — success:**
```json
{ "success": true, "message": "You're booked for Tuesday 22 December at 9:30. See you then!" }
```

**Booking — problem:**
```json
{ "success": false, "error": "SLOT_TAKEN | INVALID_INPUT | OUTSIDE_HOURS | SERVER_ERROR", "message": "Sorry, someone just took that slot. Here are the ones still free." }
```

## Project Structure

*(Planned — nothing is built yet.)*

```
barbershop/
├── public/
│   ├── index.html          # Booking page
│   ├── booking.js          # Shows free slots, sends the booking
│   └── styles.css          # Shared look
├── src/
│   ├── index.js            # Entry point: sends each request to the right place
│   ├── settings.js         # Opening hours, slot length, time zone, shop name
│   ├── slots.js            # Works out which slots exist and which are free
│   ├── bookings.js         # Create, list and cancel bookings
│   ├── owner-auth.js       # Password check, sign-in cookie, sign-out
│   └── owner-pages.js      # Password page and today's list
├── migrations/
│   └── 0001_bookings.sql   # Creates the bookings table
├── test/                   # Tests for the rules above
├── wrangler.toml           # Hosting configuration (no secrets in it)
├── package.json
└── docs/                   # The project's memory
```

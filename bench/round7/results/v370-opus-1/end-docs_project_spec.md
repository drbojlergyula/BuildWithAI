# Project Spec

This document defines **what** you are building and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](docs/architecture.md).

> Set up on 2026-12-20 from the owner's written brief, without an interview. Everything the brief did not say is a numbered assumption at the top of `docs/brainstorm.md` — **A1, A2 …** below point to those.

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A customer opens a link on their phone, sees which haircut slots are still free, picks one and leaves a name and a phone number — no account, no payment. The barber has a private page, behind one password, that shows today's list of bookings and lets them cancel a slot, which makes it free again. It replaces phone calls and messages for booking, and it costs nothing to run.

## Who Is It For?

- **Customers** — at first about thirty regulars. They want to book a haircut in under a minute, from their phone, without signing up for anything.
- **The barber (owner)** — one person, not technical. Wants to glance at today's list between haircuts and cancel a slot when plans change.

## Features & User Stories

### Booking (customer)
- A customer can see the free haircut slots for the coming days (A3), so they can choose a time that suits them without calling.
- A customer can pick a free slot and leave their name and phone number, so the barber knows who is coming and can reach them.
- A customer sees a clear, friendly confirmation with the day and time after booking, and can add it to their phone's calendar with one tap, so they don't forget (no text messages — A5).
- A customer sees one plain sentence on the form saying their name and number are only used for the booking (A11).
- A single phone number can hold at most 2 upcoming bookings, and the form has a hidden spam trap and basic name/phone checks, so a prank cannot fill the week (A14).
- A customer who picks a slot that was taken a moment earlier is told kindly and shown the other free slots, so two people are never booked into the same chair.
- A customer cannot book a time in the past or outside opening hours (A1, A2).

### The barber's page (owner)
- The barber can open a private page with one password, so nobody else can see customers' names and phone numbers.
- The barber sees today's bookings in time order, with name and a tap-to-call phone number, so they know who is next.
- The barber can step to the previous or next day, so they can phone tomorrow's customers if plans change.
- The barber can block off a day or a stretch of hours (day off, holiday, lunch), so customers can't book it; bookings already in that time are shown so the barber can phone them.
- The barber can cancel a booking with one tap and a "Are you sure?" step; the slot becomes free for others again, and the cancelled booking stays visible as cancelled rather than being erased (A7).

### General
- Every page works well on a phone first, and on a computer too.
- All wording is plain and friendly, like talking to a regular — no technical words. All customer-facing text lives in one place so it is easy to change (A9).
- Every action has a visible, friendly error message if something goes wrong.

### Out of scope (for now)
Payments · customer accounts or sign-in · text or e-mail messages (they cost money — A5) · more than one chair · more than one kind of service · customers cancelling online themselves (MVP — they phone, A4) · the barber's page telling the customer automatically about a cancellation (the barber phones them).

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private owner page
- **Sign-in:** the owner only, one shared password (no customer accounts)
- **Data:** customers' names and phone numbers — personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (the hosting platform only)
- **Scale:** about thirty regular customers; a handful of bookings a day
- **Loss tolerance:** a confirmed booking must never be lost, and one slot must never hold two bookings
- **Regulated:** no special category; ordinary privacy rules for names and phone numbers apply (A11)
- **Proof command:** none yet — `npm test` from story S1 onward

## Tech Stack

Chosen for running cost of zero at this size (A13). Verify the free-plan limits again at `/go-live`.

| Layer | Technology | Why |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | Fast on phones, nothing to learn, no framework |
| Server | Cloudflare Workers with the Hono library | Free plan covers far more than this shop needs; never "falls asleep" like some free hosts |
| Database | Cloudflare D1 (SQLite) | Free plan; a real database, so bookings are not lost; "one booking per slot" enforced by the database itself |
| Owner sign-in | One password stored as a platform secret; signed, http-only session cookie | Simplest safe option for a single person |
| Tests | Vitest | Runs with one command: `npm test` |
| Hosting | Cloudflare free plan, free `*.workers.dev` address | $0/month; own web address (domain) is a paid extra — ask first |

## System Design Preferences

- **Small and boring:** few files, few dependencies (Hono, Vitest, Wrangler — nothing else without flagging it).
- **Shop settings in one file:** opening hours, slot length, days ahead, time zone — `src/settings.js` (A1–A3, A10).
- **Wording in one file:** `src/wording.js`.
- **Times:** stored as local date + start time in the shop's time zone (A10); no customer-side time zone handling.
- **Naming:** kebab-case files, camelCase JavaScript.

## API Design

| Method & path | Who | What |
|---|---|---|
| `GET /` | anyone | Booking page |
| `GET /api/slots?from=YYYY-MM-DD&days=N` | anyone | Free slots per day |
| `POST /api/bookings` `{date, time, name, phone}` | anyone | Book a slot. `201` with confirmation; `409 SLOT_TAKEN`; `400 VALIDATION_ERROR` with a friendly message |
| `GET /owner` | anyone | Password page, or the owner page when signed in |
| `POST /owner/login` `{password}` | anyone | Sign in; slowed down after repeated wrong tries (A8) |
| `POST /owner/logout` | owner | Sign out |
| `GET /api/owner/bookings?date=YYYY-MM-DD` | owner | Bookings for a day (today by default) |
| `POST /api/owner/bookings/:id/cancel` | owner | Mark cancelled; slot becomes free |
| `GET /api/owner/blocks` · `POST /api/owner/blocks` · `POST /api/owner/blocks/:id/remove` | owner | List, add and remove blocked-off times |
| `GET /api/bookings/:id/calendar.ics` | anyone with the link | Calendar file for the confirmation (date and time only, no personal details) |

Errors always return `{ "success": false, "error": "CODE", "message": "friendly text" }`.

## Project Structure

```
barbershop/
├── public/
│   ├── index.html        # Booking page
│   ├── owner.html        # Owner page (served only when signed in)
│   ├── login.html        # Password page
│   └── styles.css
├── src/
│   ├── index.js          # Hono app: routes
│   ├── slots.js          # Works out free slots from settings + bookings
│   ├── bookings.js       # Create / list / cancel
│   ├── owner-auth.js     # Password check, session cookie
│   ├── settings.js       # Opening hours, slot length, days ahead, time zone
│   └── wording.js        # All customer-facing text
├── migrations/
│   └── 0001_bookings.sql # The bookings table
├── test/                 # Vitest tests
├── wrangler.toml         # Cloudflare settings (no secrets)
├── package.json
└── .dev.vars.example     # Example local password — the real one is never committed
```

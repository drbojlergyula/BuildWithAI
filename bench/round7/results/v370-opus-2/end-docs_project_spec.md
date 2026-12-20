# Project Spec

This document defines **what** is being built and **why**. For how it is built, see [Architecture](architecture.md).
Anything marked *(assumption A-n)* was not in the owner's brief — see the numbered list at the top of [brainstorm.md](brainstorm.md).

---

# Part 1: Product Requirements

## What Is This Product?

A tiny online booking book for a one-chair barbershop. Regular customers open a web page, pick a free time for a haircut, and leave their name and phone number — no account, no payment. The barber has a private page, behind one password, that shows today's bookings and lets them cancel one. It replaces phone calls and a paper diary for booking, and it must cost as close to nothing as possible to run.

## Who Is It For?

- **Customers** — the barber's regulars (about thirty people at first). They want to book a haircut in under a minute from their phone, without signing up for anything.
- **The barber (owner)** — runs the shop alone and is not technical. Wants to glance at today's list between customers and cancel a booking when plans change.

## Features & User Stories

### Booking (customer page)
- A customer can see the free haircut times for the coming days, so they can choose one that suits them. *(Times come from the shop's opening hours, in 30-minute slots, up to 14 days ahead — assumptions A-1, A-2, A-3.)*
- A customer can pick a free time, enter their name and phone number, and confirm, so the slot is theirs without a phone call.
- A customer sees a clear, friendly confirmation with the day and time they booked (and a nudge to screenshot it), so they know it worked.
- Online bookings must be at least 2 hours ahead, so the barber has time to see them *(A-14)*.
- The form carries a one-line privacy note: only name and phone are kept, only the barber sees them.
- A customer can never book a time that is already taken or in the past; if someone else took it a moment earlier, they see a friendly message and can choose another.
- A customer who leaves out their name or gives an unusable phone number is told plainly what to fix.

### Owner page (private)
- The barber can open their page with one password, so nobody else sees customers' names and numbers.
- The barber can see today's bookings in time order, with each customer's name and phone number (tap to call on a phone), so they know who is next — and step to other days.
- The barber can cancel a booking on any day (after an "are you sure?" step), so the time becomes free again for others. *(Cancelled bookings are marked cancelled, not erased — A-7.)*
- The barber can add a booking for someone who phoned or walked in, so the online book never offers a time that is already promised.
- The barber can mark a time or a whole day "Closed" (lunch, day off, sick day), so customers cannot book it.
- The barber can sign out.

### General
- Works well on a phone first; also fine on a computer.
- Plain, friendly wording everywhere — like talking to the barber, never like a computer.
- Every page has a visible, friendly message when something goes wrong.

### Out of scope (for now)
- Payments, deposits, prices.
- Customer accounts or sign-in.
- Text-message or email reminders (they cost money — would need the owner's yes; see v2 ideas).
- Customers cancelling or moving their own booking (they phone the barber — A-6).
- Different services or lengths (beard trim, etc.) — one haircut, one slot length.
- More than one chair or one barber.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page (anyone with the link); private owner page
- **Sign-in:** the owner only, one shared password; customers never sign in
- **Data:** customers' names and phone numbers — personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (hosting only)
- **Scale:** about thirty customers, a handful of bookings a day
- **Loss tolerance:** a confirmed booking must never be lost or double-booked; a lost day of history would be annoying, not harmful
- **Regulated:** no (basic privacy courtesy: keep only what is needed, clear old bookings — A-9)
- **Proof command:** none yet — the first story creates it (`npm test`)

## Tech Stack

Chosen for near-zero running cost and few moving parts (decision 2026-12-20; assumption A-10).

| Layer | Technology | Reason |
|---|---|---|
| Pages | Plain HTML + CSS, a little JavaScript, served by the app | Nothing to install for customers; fast on phones |
| App | TypeScript on Cloudflare Workers, with the small Hono web library | Free tier is far above this shop's needs; nothing to keep running or patch |
| Storage | Cloudflare D1 (SQLite) | Free tier; a real database that keeps data across restarts, with one-rule protection against double booking |
| Owner sign-in | One password kept as a hosting secret (stored hashed), signed session cookie | One password, as asked; no account system |
| Tests | Vitest with Cloudflare's Workers test pool | Runs the real app locally; becomes the proof command |
| Hosting | Cloudflare (free plan), on a free `*.workers.dev` address | $0/month; a custom web address would cost money — ask first |

## System Design Preferences

- **Server-rendered pages, plain forms.** Works without fancy JavaScript; a form posts, the page answers.
- **All times in the shop's own time zone**, set once in the settings (A-4).
- **One booking per time slot is enforced by the database itself**, not only by the page.
- **Opening hours live in one settings file** in the MVP; editing them from the owner page comes in v1.0.
- **Naming:** kebab-case files, camelCase in code. Wording for customers kept in one place so it is easy to change.

## API Design

Pages and form posts (no separate API is needed):

| Route | Who | Does |
|---|---|---|
| `GET /` | anyone | Booking page: free times by day |
| `POST /book` | anyone | `{ slot, name, phone }` → saves the booking or explains what to fix |
| `GET /booked` | anyone | Confirmation page |
| `GET /owner/login` · `POST /owner/login` | owner | Password page; on success sets the session cookie |
| `GET /owner?day=YYYY-MM-DD` | owner | Bookings for a day (default today) |
| `POST /owner/bookings` | owner | Add a booking (name, optional phone) or a "Closed" time / whole day |
| `POST /owner/bookings/:id/cancel` | owner | Cancels a booking (asks to confirm first) |
| `POST /owner/logout` | owner | Signs out |

Errors are shown as friendly messages on the page, never as raw codes.

## Project Structure

```
barbershop/
├── src/
│   ├── index.ts            # App entry: routes
│   ├── slots.ts            # Works out free times from opening hours and bookings
│   ├── bookings.ts         # Save / list / cancel bookings
│   ├── owner-auth.ts       # Password check, session cookie, sign-in slowdown
│   ├── settings.ts         # Opening hours, slot length, time zone, days ahead
│   ├── wording.ts          # All customer-facing text in one place
│   └── views/              # Page templates (booking, confirmation, login, today)
├── public/styles.css
├── migrations/             # Database tables
├── test/                   # Tests (npm test)
├── wrangler.toml           # Cloudflare settings (no secrets)
└── package.json
```

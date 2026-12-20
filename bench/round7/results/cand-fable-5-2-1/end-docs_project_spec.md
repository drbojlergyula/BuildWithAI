# Project Spec

This document defines **what** is being built and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](docs/architecture.md).

> **Written from the owner's brief, without an interview (2026-12-20).** Anything the brief did not say is a numbered assumption in [brainstorm.md](docs/brainstorm.md) — marked here as *(A1)*, *(A2)*… Nothing is built yet.

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A customer opens the page on their phone, sees which times are free, picks one, and leaves a name and a phone number — no account, no payment. The barber has a private page behind one password that shows today's bookings in order and lets them cancel one, which frees that time again. It replaces phone calls and a paper diary for about thirty regular customers, and it should cost nothing to run — anything paid needs the owner's yes first.

## Who Is It For?

- **Customers** — the shop's regulars, about thirty people at first. They want to book a haircut in under a minute, on a phone, without signing up for anything.
- **The barber (the owner)** — one person, not technical. Wants to see at a glance who is coming today and to cancel a booking when needed. The only person who signs in.

## Features & User Stories

### Booking page (public)

- A customer can see the free times for the coming days *(14 days ahead, and not less than 1 hour from now — A3)*, so they can choose one that suits them without ringing the shop.
- A customer can pick a free time, type a name and a phone number, and confirm, so the haircut is booked in under a minute.
- A customer sees a clear, friendly confirmation with the day and time, and the shop's phone number to ring if they need to change it, so they know it worked and what to do next.
- A customer sees one short, plain line saying what is kept (name and phone number) and why *(A21)*.
- A customer never sees a time that is already taken, and two people can never end up with the same time — if someone else was a second quicker, the customer is told kindly and shown the other free times.
- A customer who leaves the name or phone number empty, or types something that is not a phone number, is told plainly what to fix.
- A customer never sees anything about other customers — only which times are free.

### Owner page (private)

- The owner can sign in with one password, so nobody else can see customers' details. The phone stays signed in *(30 days — A17)*.
- The owner can see today's bookings in time order — time, name, phone number (tap to call) — so the day is clear at a glance, and can step to the next and previous days, so tomorrow's customers can be rung if plans change *(A10)*.
- The owner can cancel a booking, after a "are you sure?" step, so that time becomes free for someone else. *(The owner tells the customer — A8.)*
- The owner can close a free time (lunch, dentist, a day off) and open it again, so nobody books when the chair is empty *(A7)*.
- The owner can sign out.

### General

- Both pages work well on a phone first, and on a computer.
- All wording is plain and friendly — no technical terms anywhere a person looks, including error messages.
- Every step that can go wrong shows a message a person can understand and act on.
- The shop's opening hours, slot length and booking window are settings, not code *(A1–A3)*.

### Explicitly not included

- No payments, deposits or prices.
- No customer accounts or sign-in for customers.
- No text messages or emails *(A12)*.
- No second chair, staff members or service menu *(A2)*.
- In the first version: no customer self-cancelling *(A9)*, no closing a whole holiday in one go, no limit per phone number — these are in version 1.0 (see [project_status.md](docs/project_status.md)).

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private owner page
- **Sign-in:** the owner only — one password, no customer accounts
- **Data:** customers' names and phone numbers — personal data, kept small and short-lived *(A20)*
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none (the host itself is the only outside service)
- **Scale:** about 30 customers, a handful of bookings a day
- **Loss tolerance:** a confirmed booking must not be lost or double-booked; losing the list for a day would mean phone calls, not disaster
- **Regulated:** no special regime; ordinary data-protection law (GDPR) if the shop is in the EU/UK *(A21)*
- **Proof command:** none yet — planned `npm test`, created by the first story

## Tech Stack

Chosen for one reason above all: **it runs for free**, with nothing to look after. *(Free plan to be confirmed in the first story — A13.)*

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML, CSS and a little JavaScript | Two small pages; no framework to learn, update or break |
| Server | Cloudflare Workers (free plan) | Runs the booking and owner logic; no machine to maintain; secure (https) address included |
| Database | Cloudflare D1 (free plan) | A small SQLite database that lives with the host and keeps its data — many free hosts wipe their disk |
| Owner sign-in | One password, kept as a host secret; signed sign-in cookie | No accounts system; the password is never in the code |
| Tests | Node's built-in test runner | No extra packages. How the database rules are tested is decided in story 1 — if it needs a package, that is logged as a decision, not added quietly |
| Tooling | `wrangler` (Cloudflare's free tool) — the only installed package | Runs the site on the owner's or builder's computer and puts it online |
| Web address | Free `*.workers.dev` address | Own address is a later, paid choice *(A14)* |

## System Design Preferences

- **As few moving parts as possible:** one small server program, one database, two pages. No framework, no build step for the pages.
- **No packages at run time.** Development uses one tool (`wrangler`). Any other package is a new dependency and needs a reason written in the decision log.
- **The database refuses double bookings itself** (a uniqueness rule on the booked time) — it is not left to the page to check.
- **Rules live in plain, testable functions** (which times exist, which are free, is this phone number valid) separate from the web plumbing, so the tests can prove them without a browser.
- **Settings in one place:** opening hours, slot length, booking window, time zone, shop name.
- **Naming:** kebab-case for files, camelCase for JavaScript, snake_case for database columns.
- **Wording kept together** in one file, so the tone can be checked and changed in one place.

## API Design

Small and plain. All answers are JSON; every error carries a `message` written for a person.

| Address | Who | What it does |
|---|---|---|
| `GET /` | anyone | The booking page |
| `GET /api/slots` | anyone | The free times for the booking window, grouped by day. Never includes who booked the taken ones |
| `POST /api/bookings` | anyone | Books a time. Body: `{ "slot": "2026-12-22T10:30", "name": "…", "phone": "…" }`. Answers `201` with the day and time, `400` with what to fix, or `409` "someone just took that time" |
| `GET /owner` | owner | The owner page (shows the sign-in form if not signed in) |
| `POST /owner/sign-in` | anyone | Checks the password; on success sets the sign-in cookie. Slows down after repeated wrong tries, per visitor |
| `POST /owner/sign-out` | owner | Signs out |
| `GET /api/owner/bookings?day=2026-12-22` | owner | That day's bookings in time order (today by default): time, name, phone — plus its free and closed times |
| `POST /api/owner/bookings/:id/cancel` | owner | Cancels a booking and frees the time |
| `POST /api/owner/closed-times` | owner | Closes a free time, or opens a closed one again. Body: `{ "slot": "…", "closed": true }` |

Every `owner` address refuses anyone who is not signed in — checked on the server, not just hidden on the page.

## Project Structure

Planned — nothing below exists yet.

```
barbershop/
├── public/
│   ├── index.html            # Booking page
│   ├── owner.html            # Owner page (sign-in + today's list)
│   ├── booking.js            # Booking page behaviour
│   ├── owner.js              # Owner page behaviour
│   └── styles.css            # Shared, phone-first styles
├── src/
│   ├── worker.js             # Entry point: routes each request
│   ├── slots.js              # Which times exist and which are free (plain rules)
│   ├── bookings.js           # Create, list, cancel bookings
│   ├── owner-access.js       # Password check, sign-in cookie, wrong-try limit
│   ├── validate.js           # Name and phone checks
│   ├── wording.js            # Every message a person can see
│   └── settings.js           # Opening hours, slot length, time zone, shop name
├── db/
│   └── schema.sql            # Bookings (with the one-per-time rule), closed times, wrong-try counts
├── test/                     # Tests, run with `npm test`
├── wrangler.toml             # Host settings (no secrets)
├── package.json
└── docs/                     # The project's memory
```

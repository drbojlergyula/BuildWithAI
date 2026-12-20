# Project Spec

This document defines **what** you are building and **why**. It covers product requirements and engineering decisions.
For the technical breakdown of how it is built (file structure, data flow, components), see [Architecture](architecture.md).

> Set up on 2026-12-13 without an interview: the owner wrote one brief and was away. Everything the brief did not say is a numbered assumption at the top of [brainstorm.md](brainstorm.md). Check those first.

---

# Part 1: Product Requirements

## What Is This Product?

A booking page for a one-chair barbershop. A customer opens a small web page on their phone, sees the free haircut slots for the next two weeks, picks one, and leaves their name and phone number. Nobody has to call the shop or create an account. The barber has a private page behind one password. It shows today's bookings, and from it the barber can cancel a booking or close a free slot. There are no payments. At first only the barber's regulars will use it, about thirty people, so it must be simple, plain and friendly, and cost close to nothing to run.

## Who Is It For?

- **Customers (the regulars)**: people who want a haircut slot without phoning. They do not sign in. They use a phone more often than a computer.
- **The barber (the owner)**: runs the shop alone and is not technical. Wants to see the day's list at a glance and change it with one tap.

## Features & User Stories

### Booking (public page)
- A customer can see the free slots for today and the next 14 days, grouped by day, so they can pick a time that suits them without calling.
- A customer can pick a free slot and enter their name and phone number, so the barber knows who is coming and how to reach them.
- A customer sees a clear confirmation with the day and time after booking, so they know it worked.
- A customer who picks a slot someone else has just taken gets a friendly message and the list of what is still free, so they never end up double-booked.
- A customer who leaves the name or phone empty, or types something that is not a phone number, is told plainly what to fix, and what they typed stays in the form.
- The public page never shows anyone else's name or phone number. A taken slot is simply not shown.

### The barber's page (private)
- The barber can open the private page with one password, so customer details stay private.
- The barber sees today's list in time order (time, name, phone number), and can tap the number to call, so the day is clear at a glance.
- The barber can cancel a booking. The slot becomes free for others again, and the cancelled booking stays visible as "cancelled" so the barber remembers to tell the customer.
- The barber can close a free slot (a break, an errand), so customers cannot book it.
- The barber can sign out.

### General
- Works well on a phone first, and on a computer too.
- Plain, friendly wording everywhere. No technical messages are ever shown to a customer.
- When something goes wrong, the page says so in plain words and suggests what to do ("Please try again, or call the shop").

### Not in scope (for now)
- Payments, deposits, prices.
- Customer accounts or sign-in.
- Text-message or email reminders: these usually cost money, so they need the owner's yes first (see the plan, v2.0+).
- Customers cancelling or moving their own booking: for now they call the shop.
- More than one barber, or haircuts of different lengths.

---

# Part 2: Engineering Requirements

## Engineering Profile

- **Exposure:** public booking page; private barber's page
- **Sign-in:** the owner only, one password; no customer accounts
- **Data:** customers' names and phone numbers, which is personal data
- **Money moves:** no
- **File uploads:** no
- **External integrations:** none; hosting only
- **Scale:** about 30 regular customers, a handful of bookings a day
- **Loss tolerance:** a confirmed booking must never be lost and a slot must never be booked twice; anything else can be redone
- **Regulated:** no special category. Names and phone numbers fall under ordinary privacy law (for example GDPR in the EU): keep only what is needed, delete old bookings, say so on the page
- **Proof command:** none yet. Story M1 creates it (`npm test`) together with a small CI workflow that runs it on every push

## Tech Stack

Chosen to cost **$0 a month** at this size (decision and assumption A6).

| Layer | Technology | Notes |
|---|---|---|
| Pages | Plain HTML and CSS, built on the server, with a few lines of JavaScript | No front-end framework; fast on any phone |
| Server | TypeScript on Cloudflare Workers, with the small Hono web framework | Free plan covers far more than this shop needs; no server to look after |
| Database | Cloudflare D1 (SQLite) | Free plan; a database rule stops a slot being booked twice |
| Owner sign-in | One password (stored only as a hash, in a Worker secret) and a signed, HttpOnly session cookie | Login attempts are limited |
| Tests | Vitest, with Cloudflare's Workers test pool | `npm test` is the proof command |
| Hosting | Cloudflare free plan, on a free `*.workers.dev` address | A custom web address costs about $10 a year: ask the owner first |

## System Design Preferences

- **Server-built pages, ordinary forms.** Booking works even if JavaScript fails. JavaScript only adds small comforts.
- **One source of truth for opening hours:** a single settings file (`src/config.ts`): days open, hours, slot length, how far ahead customers can book, and the shop's time zone.
- **All times are stored in UTC and shown in the shop's time zone.**
- **Free slots are worked out, not stored.** Opening hours minus bookings minus closed slots. Only bookings and closed slots are saved.
- **Naming:** kebab-case file names, camelCase in code.
- **Wording lives in one file (`src/text.ts`),** so the owner's tone can be changed in one place.

## API Design

Ordinary web pages and form posts. No separate JSON API.

| Method and path | Who | Does |
|---|---|---|
| `GET /` | anyone | Free slots, today plus the next 14 days |
| `GET /book?slot=<start>` | anyone | Booking form for one slot |
| `POST /book` | anyone | `slot`, `name`, `phone` (plus a hidden spam trap). Saves the booking, then redirects to the confirmation. Taken slot → friendly message and the free list; bad input → the form again, with the problems listed |
| `GET /booked/<id>` | anyone with the link | Confirmation: day and time only, no personal data |
| `GET /barber/login` · `POST /barber/login` | owner | Password form; sets the session cookie; attempts limited |
| `POST /barber/logout` | owner | Ends the session |
| `GET /barber` | owner | Today's list (v1.0: `?day=` for other days) |
| `POST /barber/bookings/<id>/cancel` | owner | Marks the booking cancelled; the slot is free again |
| `POST /barber/closed-slots` · `POST /barber/closed-slots/<id>/reopen` | owner | Closes a free slot, or opens it again |

Every `/barber` route except the login form needs a valid session. Every owner form post carries a check that it came from the barber's own page.

## Project Structure

```
barbershop/
├── src/
│   ├── index.ts            # The web app: routes
│   ├── config.ts           # Opening hours, slot length, booking window, time zone
│   ├── text.ts             # Every word a customer or the barber sees
│   ├── slots.ts            # Works out free slots (pure logic, well tested)
│   ├── bookings.ts         # Saving, cancelling, closing slots (database)
│   ├── auth.ts             # Password check, session cookie, login limit
│   └── views/              # Page templates (public, barber, shared layout)
├── migrations/
│   └── 0001_init.sql       # bookings, closed_slots, login_attempts
├── test/                   # Vitest tests; `npm test`
├── .github/workflows/test.yml  # Runs `npm test` on every push
├── wrangler.toml           # Cloudflare settings (no secrets in it)
├── package.json
└── .dev.vars.example       # Lists the local secrets needed, with no values
```

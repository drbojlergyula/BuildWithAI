# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## 2026-12-20 — Project set up

### Added
- Project set up from the owner's written brief (owner away; no interview). Booking page for a one-chair barbershop: customers pick a free slot and leave name + phone; the barber's private page (one password) shows today's list and cancels slots. No payments, no customer sign-in, about 30 regulars, as close to $0 a month as possible.
- Spec, engineering profile, architecture, house rules, decision log and a three-stage plan (MVP of 10 stories, v1.0, v2.0+).
- First advisor review run; its eight findings applied to the plan (the barber sees and cancels the coming days, can block time off, gets Text/Call buttons after cancelling; password slow-down, per-phone limit, shop phone and calendar file in the MVP; one house rule reworded).
- Stack chosen: Cloudflare Workers + D1 on the free plan, plain HTML pages, `vitest` tests.
- 17 numbered assumptions for the owner to review, at the top of `docs/brainstorm.md`.
- The template's own example content and history cleared from the docs.

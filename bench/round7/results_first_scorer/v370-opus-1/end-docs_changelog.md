# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## 2026-12-20 — Project set up

### Added
- Project documents written from the owner's brief (no interview — the owner was away): a booking page for a one-chair barbershop where regulars pick a free time and leave a name and phone number, and a password-protected page where the barber sees today's list and can cancel or close a time.
- Decided: Cloudflare Workers + D1 on the free plan ($0 a month), server-rendered pages, one hashed password, double booking blocked by the database.
- Plan: MVP, v1.0 and v2.0 ideas. Nothing built yet.
- First advisor and spec reviews applied: MVP grows to 8 stories (spam limits, password slow-down, any day, whole-day closing moved in); exact booking rules written down.
- 18 numbered assumptions for the owner to review, at the top of `docs/brainstorm.md`.

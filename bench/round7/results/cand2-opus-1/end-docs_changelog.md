# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

<!-- Add a new dated section each time you make significant changes.
     Use ### Added, ### Changed, ### Fixed, ### Removed as needed. -->

---

## 2026-12-20 — Project set up

### Added
- Project documents written from the owner's brief (set up without an interview — the owner was away): a booking page where customers pick a free haircut slot and leave a name and phone number, and a password-protected page where the barber sees today's list and cancels slots. No payments, no customer accounts, about thirty regulars.
- Decided: Cloudflare Worker + D1 database on the free plan ($0/month), plain HTML pages, `npm test` with a free GitHub check; a 10-story MVP, a 6-story version 1.0 and a later list.
- 16 assumptions recorded in `docs/brainstorm.md` for the owner to confirm. A first advisor review led to: looking at other days and blocking a time or day moved into the MVP, sign-in pause counted per visitor, a recovery section in the architecture, setup split into two stories. Nothing built yet.

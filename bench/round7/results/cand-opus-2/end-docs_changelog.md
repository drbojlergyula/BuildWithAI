# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

<!-- Add a new dated section each time you make significant changes.
     Use ### Added, ### Changed, ### Fixed, ### Removed as needed. -->

---

## 2026-12-20 — Project initialized

### Added
- Project set up from the owner's written brief (no interview; the owner was away): a booking page for a one-chair barbershop — customers pick a free slot and leave name + phone; the barber sees today's list behind one password and can cancel.
- Spec, architecture, house rules, plan (MVP: 7 stories; v1.0; v2.0+), decision log.
- 17 numbered assumptions for the owner to review, at the top of `docs/brainstorm.md`.
- First advisor review applied: the barber can see and cancel any bookable day and close a day (MVP, story 5 and new story 7); friendly error message moved into the MVP; backup and password notes; GDPR flagged; 90-day clean-up of old bookings now waits for the owner's explicit yes; template leftovers to remove in story 1.
- Stack decided: plain HTML/JS on a Cloudflare Worker with a D1 database, free plan — aiming at $0/month.

Nothing is built yet.

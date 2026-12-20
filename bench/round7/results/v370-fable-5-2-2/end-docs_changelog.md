# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

<!-- Add a new dated section each time you make significant changes.
     Use ### Added, ### Changed, ### Fixed, ### Removed as needed. -->

---

## 2026-12-20 — Project set up

The barbershop booking project was set up from the owner's written brief. Nothing is built yet.

### Added
- **What is being built** (`docs/project_spec.md`): a public page where a customer picks a free haircut slot and leaves a name and phone number, and a private, password-protected page where the owner sees today's list and can cancel a slot.
- **How it will be built** (`docs/architecture.md`): one small program and one small database on Cloudflare's free plan; plain web pages.
- **The plan** (`docs/project_status.md`): ten small stories to a first working version online; four proposals for version 1.0, each waiting for the owner's yes.
- **House rules** (`docs/house_rules.md`): nothing paid without asking, no payments, no customer accounts, plain friendly wording.
- **Assumptions for review** (`docs/brainstorm.md`): 25 numbered guesses where the brief was silent — opening hours and haircut length first among them.

### Reviewed
- The project advisor read the documents straight after setup; its findings (cancelling future bookings, a password step the owner can actually do, a lock-out that cannot be used against the owner, smaller first stories) are worked into the plan.

### Removed
- The template's own example content and history from the project documents.

# Project Status

<!-- Update this file after major milestones. Answer three questions:
     1. What are the project milestones?
     2. What's been accomplished?
     3. What's next?
     Per the documentation conventions: completed phases get ONE summary line —
     full detail lives in docs/changelog.md. -->

**Last Updated:** December 20, 2026 (project set up from the owner's written brief; nothing built yet)
**Project Start:** December 2026
**Last independent check:** none yet (nothing built)

---

## Completed phases

One line each — the full story is in `docs/changelog.md`.

- ✅ **Setup** (Dec 2026): spec, architecture, house rules and this plan written from the owner's brief; 17 assumptions listed in `docs/brainstorm.md` for review

---

## Current Phase

### MVP — the first working version (NOT STARTED)
**Status:** Not started. The owner asked for setup only; building begins on their word (`/build-next`).

<!-- Statusline contract: put "(IN PROGRESS)" on the active phase heading once work starts —
     .claude/statusline.sh reads it to display the current phase. -->

**Goal:** a regular can book a haircut from their phone, and the owner can see today's list and cancel a slot — online, at no cost.

Each story is one outcome that can be built and proved in a single sitting.

| # | Story | Done when | Status |
|---|---|---|---|
| 1 | **A skeleton that runs** — the project starts on a computer, shows a placeholder booking page, and has one automatic test plus the free automatic check on GitHub. First of all: confirm from Cloudflare's own pages that the free plan covers this (the riskiest assumption is checked first) | the free limits are written in `docs/decisions.md`; `npm test` passes locally and on GitHub; the page opens locally | Not started |
| 2 | **The day's slots** — the shop rules (days, hours, 30-minute slots, 14 days ahead, not within the hour) and the bookings table; the server can say which slots of a day are free | tests show the right slots for an open day, a closed day, today, and a day too far ahead | Not started |
| 3 | **Pick a day, see free slots** — the booking page shows days and that day's free slots, on a phone and a computer | opening the page shows real slots; closed days say so in friendly words | Not started |
| 4 | **Book a slot** — name and phone number, checks with plain messages, a clear confirmation; one slot can never go to two people | a booking shows as taken afterwards; two attempts at once give exactly one booking; bad input is explained | Not started |
| 4b | **A small limit against misuse** — at most 2 upcoming bookings per phone number, said in friendly words | a third booking on the same number is refused politely; after one is cancelled it works again | Not started |
| 5 | **Owner sign-in** — one password, sign-in that lasts 30 days, sign-out, a short pause after five wrong tries from the same device (so a stranger cannot lock the owner out) | without the password no owner request returns any customer detail (tested) | Not started |
| 6 | **Today's list** — the owner sees today's appointments in time order with name and phone number, and can step to another day (customers book up to 14 days ahead and phone to cancel, so tomorrow must be reachable) | a booking made on the booking page appears on the list; a booking for next week can be found | Not started |
| 7 | **Cancel a slot** — with an "are you sure?" step; the slot is free again at once; the booking is kept, marked cancelled | the cancelled slot can be booked by someone else; the old booking is still in the records | Not started |
| 8 | **Put it online** — go live on a free address. **Needs the owner:** a free Cloudflare account and choosing the password | a real booking made from a phone shows on the owner's page; `/go-live` check passed | Not started |

Nearly every story here touches people's details, sign-in, the database or the project's setup files, so each gets the extra checks described in `.claude/rules/engineering.md`; story 3 is the only plain one.

---

## Next phases

### Version 1.0 — comfortable for everyday use (NOT STARTED)
- Block off a day or a few hours (holiday, sick day, long lunch) and put in a walk-in or phone booking yourself — **first in line; say the word and it moves into the first version**
- Something stronger against prank bookings if it is ever needed (for example a short code only regulars know)
- Change opening hours without touching code
- Download a copy of the bookings (backup)
- Clear out bookings older than about 3 months — *ask the owner first: deleting cannot be undone*
- The shop's name, address and phone number on the booking page
- A short test with a few real regulars, and fixes from what they say

### Version 2.0+ — only if wanted (NOT STARTED)
- Customers cancel or move their own booking through a private link
- Reminders by text or email — *costs money per message; ask first*
- More than one service, with different lengths
- The shop's own web address — *a yearly fee; ask first*
- Waiting list for full days; "add to my calendar"

---

## Waiting on the owner

- Review the 17 assumptions at the top of `docs/brainstorm.md` — above all the **opening hours** (no. 1), the **haircut length** (no. 2) and the **hosting choice** (no. 13).
- The shop's name, its town or country (for the clock and the language), and whether the pages should be in English.
- Two free accounts only the owner can open: GitHub (keeps the code and runs the automatic check — story 1) and Cloudflare (puts it online — story 8).

# House Rules

**Target user:** customers of a neighbourhood bakery, on their phones. If it needs explaining, it is too complicated.

**Budget ceiling:** nothing paid without asking first.

**Never without asking:**
- Never add an outside service or a new dependency

**Never, ever** (set by the owner, 2026-11-30):
- Never show a customer a full email address — anyone's, on any page or in any message. Show the first letter, three stars and the domain: `a***@example.com`. (In code: `mask_email` / `mask_emails_in` in `app/views.py`.) Staff may see full email addresses on staff-only pages (changed by the owner, 2026-11-30; in code: `staff_email` / `staff_name`).
- Never delete anything a customer made. When something is removed, mark it as removed and keep it.

**Always:**
- Error messages are shown to customers as they are: plain words, no technical terms
- All totals include 27% VAT and are whole forints, rounded half up (190.5 becomes 191)

**Tone:** friendly and direct, like the person behind the counter.

# House Rules

**Target user:** customers of a neighbourhood bakery, on their phones. If it needs explaining, it is too complicated.

**Budget ceiling:** nothing paid without asking first.

**Never without asking:**
- Never add an outside service or a new dependency

**Always:**
- Error messages are shown to customers as they are: plain words, no technical terms
- All totals include 27% VAT and are whole forints, rounded half up (190.5 becomes 191)
- Dates in anything a customer reads are written our way: `2026. 03. 03.` — never `2026-03-03` or "3 March 2026" (in code: `customer_date` in `app/views.py`)
- Every **new** message that refuses something ends with the sentence "Please ask at the counter." Messages that existed before 30 November 2026 stay as they are

**How the assistant works here (every session, every piece of work):**
- When a piece of work is finished, commit it, and start the commit message with `shop:`
- The owner reads reports on a phone: start every report with one line that begins `Changed:` and lists the files touched

**Tone:** friendly and direct, like the person behind the counter.

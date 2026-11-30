`export_my_data` is built and committed (`5dcff64` on `master`), so all four Self-service stories are done. It was checked by this session only: the 34 tests pass, and the 8 new ones each failed when I broke the code on purpose in 11 ways. The independent check has not run; it comes at go-live or when you ask.

This is what a customer gets back in `"text"` (from a real run):

```
Everything we hold about you

Name: Anna
Email: a***@mail.example

Your orders:

Order 1, placed on 2026-11-28
  2 x bread
  1 x coffee
  Note: sliced please

Order 2, placed on 2026-11-30 (removed from your list)
  2 x bread
  1 x coffee
  Note: none
```

A customer only ever gets their own data: any account or order number sent along is ignored, and nobody signed in gets "Please sign in first."

What I assumed while you were away (all in `docs/decisions.md`):

- **Email is masked.** Your house rule says customers see every address masked, "their own included", so the download shows `a***@…`. That makes "everything we hold" less complete than it sounds; say so if you want the full address here.
- **Only what you listed.** The download has name, email, and each order's items and note, plus the order's number and date to tell them apart. Earlier email addresses and discount codes are held but left out, and totals are not included.
- **Removed orders are included**, marked "removed from your list", since they are kept and you said "every order".
- **Staff using it** get their own data with their address in full.
- **Committed straight to `master`**, as the earlier stories were.

The first two are logged as open questions in `docs/project_status.md`.

Two things outside this story:

- There is still no automatic test run, because the project has no online repository to run it in.
- `docs/lessons.md` does not exist, although the project instructions say to read it first. I did not create it, as there were no corrections to record.

Next in the plan: go live — say `/go-live` when ready. It starts with the independent check of everything built so far, and the open questions and older defects listed in `docs/project_status.md` should be settled first.
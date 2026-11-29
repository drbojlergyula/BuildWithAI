Nothing changes in what I reported: today's job is built and saved, and one independent re-check of the email masking is still owed before go-live.

Since that report I made one more small fix, saved as a second commit: invisible control characters next to the at sign no longer stop an address from being masked. The tests pass (`python3 -m unittest -q`, 19 tests).

My own final sweep, one character at a time through every Unicode character around the at sign, found no remaining leak. The only texts it still flags have a visible symbol standing on its own between the at sign and the domain (for example `anna @_ example.com`), which I treat as not an address.

Next in the plan: a customer can remove an order from their list — say `/build-next` when ready.
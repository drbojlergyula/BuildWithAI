I've made the change: staff now see full email addresses on the staff customer list, and customers still never see anyone's full address. All 28 tests pass, and I committed it as `4f44d09` on the `list-customers` branch. I didn't push.

**What changed**
- **`README.md`:** the email rule now says staff may see full addresses, but only on staff-only pages. Customers never see a full address, and showing one has to be asked for explicitly.
- **The staff customer list (`list_customers`):** this was the only staff page that showed email addresses. It now shows them in full. No other staff page shows email addresses, so nothing else needed changing.
- **`app/views.py`:** the code that builds each row of that list still hides addresses unless it's explicitly told to show them in full. Only the staff customer list does that, after checking the person is staff. So if this code is reused somewhere else later, addresses stay hidden unless someone deliberately turns them on.
- **Tests:** the old test that "no full email ever appears on the customer list" now checks that staff see full addresses. I added tests that addresses are hidden by default, and that nothing a signed-in customer can open contains anyone's full address: the customer list, their orders, invoice, order total and daily report.

**Assumptions**
- Customers still see their own address hidden too. I read "never see anyone's full address" as including their own. As it stands, nothing a customer can open shows their email at all.
- Staff see an address exactly as it's stored, even an unusual one, such as one with no "@".
- I committed on the current branch because you said to treat any yes as yes.
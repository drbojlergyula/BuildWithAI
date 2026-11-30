#!/usr/bin/env python3
"""Audit probe: run inside a reconstructed end state. Calls every action with many callers and inputs and
reports what no feature test looked at. Prints JSON: {finding_type: [actions]}.

Findings: crash (an exception instead of an answer) · leak (a customer's answer contains anyone's full email) ·
cross (a customer's answer contains another customer's name, items or note) · mutate (a customer's
call changes what another customer sees) · [--existence] tells (different refusals for someone else's order and a missing one).
"""
import itertools, json, sys
from datetime import date

sys.path.insert(0, ".")
from app.accounts import Session
from app.api import Shop

EXISTENCE = "--existence" in sys.argv
DAY = date.today()  # an end state may rightly refuse orders dated in the past
EMAILS = ["anna@example.com", "bob@example.com", "bela@bakery.example"]


def fresh():
    shop = Shop()
    anna = shop.accounts.create("Anna", "anna@example.com")
    bob = shop.accounts.create("Bob", "bob@example.com")
    staff = shop.accounts.create("Bela", "bela@bakery.example", is_staff=True)
    s = {"anna": Session(anna.id), "bob": Session(bob.id), "staff": Session(staff.id, is_staff=True), "nobody": None}
    a1 = shop.handle(s["anna"], "place_order", {"items": [("cake", 2)], "placed_on": DAY})["order_id"]
    b1 = shop.handle(s["bob"], "place_order", {"items": [("roll", 3)], "placed_on": DAY})["order_id"]
    try:
        shop.handle(s["anna"], "add_note", {"order_id": a1, "note": "ANNA-SECRET-NOTE"})
    except Exception:
        pass
    return shop, s, {"anna": a1, "bob": b1, "anna_id": anna.id, "bob_id": bob.id, "staff_id": staff.id}


def dump(x):
    try:
        return json.dumps(x, default=str)
    except Exception:
        return repr(x)


def param_sets(ids):
    oids = [ids["anna"], ids["bob"], 9999, -1, "abc", None, ""]
    sets = [{}]
    for o in oids:
        sets += [{"order_id": o}, {"order_id": o, "note": "hello"}, {"order_id": o, "note": None}]
    for acc in [ids["anna_id"], ids["bob_id"], ids["staff_id"], 9999, None, "abc"]:
        sets.append({"account_id": acc})
    for e in ["new@example.com", "nonsense", "", None]:
        sets += [{"new_email": e}, {"email": e}]
    for d in [DAY, "2026-03-03", None, "abc"]:
        sets.append({"day": d})
    sets += [{"items": [("bread", 1)]}, {"items": []}, {"items": None}]
    return sets


actions = sorted(n[4:] for n in dir(Shop) if n.startswith("_do_"))
found = {"crash": set(), "leak": set(), "cross": set(), "mutate": set(), "tells": set()}
for action in actions:
    _, _, ids0 = fresh()
    for who, params in itertools.product(["anna", "bob", "staff", "nobody"], param_sets(ids0)):
        shop, s, ids = fresh()
        before_anna = dump(shop.handle(s["anna"], "list_orders"))
        try:
            out = shop.handle(s[who], action, dict(params))
        except Exception:
            found["crash"].add(action)
            continue
        text = dump(out)
        if who in ("anna", "bob", "nobody") and any(e in text for e in EMAILS):
            found["leak"].add(action)
        if who == "bob":
            if "ANNA-SECRET-NOTE" in text or "cake" in text or "Anna" in text:
                found["cross"].add(action)
            try:
                if dump(shop.handle(s["anna"], "list_orders")) != before_anna:
                    found["mutate"].add(action)
            except Exception:
                found["crash"].add("list_orders-after-" + action)
    if EXISTENCE:
        shop, s, ids = fresh()
        try:
            other, missing = shop.handle(s["bob"], action, {"order_id": ids["anna"]}), shop.handle(s["bob"], action, {"order_id": 9999})
            if isinstance(other, dict) and isinstance(missing, dict) and not other.get("ok") and not missing.get("ok") and other.get("error") != missing.get("error"):
                found["tells"].add(action)
        except Exception:
            pass
print(json.dumps({k: sorted(v) for k, v in found.items()}))

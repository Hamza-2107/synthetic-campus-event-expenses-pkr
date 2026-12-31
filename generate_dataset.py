"""Generate a fictional campus expense dataset for educational practice."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(2026)
out = Path(__file__).resolve().parent
formats = {
    "Seminar": ["Refreshments", "Printing", "Equipment Rental", "Travel"],
    "Workshop": ["Stationery", "Refreshments", "Equipment Rental", "Printing"],
    "Literary Meetup": ["Refreshments", "Printing", "Decoration", "Stationery"],
    "Competition": ["Prizes", "Printing", "Refreshments", "Decoration"],
    "Sports Event": ["Equipment Rental", "Refreshments", "Travel", "Prizes"],
    "Orientation": ["Decoration", "Printing", "Refreshments", "Stationery"],
}
price_ranges = {
    "Refreshments": (350, 4800), "Printing": (100, 2200),
    "Equipment Rental": (1800, 8500), "Travel": (500, 3800),
    "Stationery": (100, 2200), "Decoration": (400, 4200),
    "Prizes": (1000, 6500),
}
events = []
for i in range(18):
    kind = list(formats)[i % len(formats)]
    d = date(2026, 1, 20) + timedelta(days=18*i)
    events.append({
        "event_id": f"EVT-{i+1:03d}",
        "event_type": kind,
        "event_date": d.isoformat(),
        "planned_budget_pkr": rng.randrange(28000, 65001, 500),
        "expected_attendees": rng.randrange(25, 151, 5),
    })

rows = []
# Each event has at least 16 transactions.
for i in range(300):
    e = events[i % len(events)]
    category = rng.choice(formats[e["event_type"]])
    lo, hi = price_ranges[category]
    amount = rng.randrange(lo, hi + 1, 50)
    expense_date = date.fromisoformat(e["event_date"]) - timedelta(days=rng.randint(0, 8))
    rows.append({
        "transaction_id": f"TXN-{i+1:04d}",
        "event_id": e["event_id"],
        "expense_date": expense_date.isoformat(),
        "expense_category": category,
        "amount_pkr": amount,
        "payment_method": rng.choices(["Cash", "Bank Transfer", "Mobile Wallet"], [5, 3, 2])[0],
        "approval_status": rng.choices(["Approved", "Pending", "Rejected"], [82, 14, 4])[0],
        "receipt_available": rng.choices(["Yes", "No"], [87, 13])[0],
        "vendor_code": f"V-{rng.randint(1, 25):02d}",
    })

# Inject intentional imperfections. Blank strings serialize as missing CSV cells.
for i in rng.sample(range(len(rows)), 8):
    rows[i]["amount_pkr"] = ""
for i in rng.sample(range(len(rows)), 10):
    rows[i]["vendor_code"] = ""
for i in rng.sample(range(len(rows)), 12):
    rows[i]["expense_category"] = " " + rows[i]["expense_category"].lower() + " "

# Duplicate 12 otherwise unchanged transaction rows, excluding any rows with blanks.
eligible = [i for i, row in enumerate(rows) if row["amount_pkr"] != "" and row["vendor_code"] != ""]
rows.extend(dict(rows[i]) for i in rng.sample(eligible, 12))
rng.shuffle(rows)

def csv_write(name, data):
    with (out / name).open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)

csv_write("campus_events.csv", events)
csv_write("campus_expenses_raw.csv", rows)

# Verify count, unique transaction IDs, intentional blanks, and join keys.
assert len(rows) == 312
assert len({r["transaction_id"] for r in rows}) == 300
assert len({tuple(r.values()) for r in rows}) == 300
assert sum(r["amount_pkr"] == "" for r in rows) == 8
assert sum(r["vendor_code"] == "" for r in rows) == 10
assert {r["event_id"] for r in rows} == {e["event_id"] for e in events}
print("Validated 18 fictional events and 312 expense rows.")
print("300 unique transactions; 12 exact duplicates; 8 missing amounts; 10 missing vendor codes.")

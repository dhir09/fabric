"""Creates the retail practice dataset. The same seed always gives the same files."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(700)
OUT = Path(__file__).parent / "retail"
OUT.mkdir(exist_ok=True)

CITIES = ["Ahmedabad", "Surat", "Vadodara", "Rajkot", "Mumbai", "Pune"]
SEGMENTS = ["Consumer", "Corporate", "Small Business"]
PRODUCTS = [
    ("Notebook A5", "Stationery", 60), ("Gel Pen Pack", "Stationery", 120),
    ("Desk Organiser", "Stationery", 450), ("Office Chair", "Furniture", 6500),
    ("Study Table", "Furniture", 8200), ("Bookshelf", "Furniture", 4800),
    ("Wireless Mouse", "Electronics", 799), ("Keyboard", "Electronics", 1299),
    ("USB Hub", "Electronics", 999), ("Webcam", "Electronics", 2499),
    ("Table Lamp", "Home", 1150), ("Wall Clock", "Home", 850),
]


def write(name, header, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


customers = [
    [f"C{i:03d}", f"Customer {i:03d}", random.choice(CITIES), random.choice(SEGMENTS)]
    for i in range(1, 61)
]
products = [[f"P{i:02d}", *p] for i, p in enumerate(PRODUCTS, 1)]


def order(number, start, days):
    product = random.choice(products)
    status = random.choices(["Completed", "Pending", "Cancelled"], [80, 12, 8])[0]
    return [
        f"O{number:05d}", (start + timedelta(days=random.randrange(days))).isoformat(),
        random.choice(customers)[0], product[0], random.randint(1, 5), product[3], status,
    ]


october = [order(n, date(2026, 10, 1), 31) for n in range(1, 301)]
november = [order(n, date(2026, 11, 1), 30) for n in range(301, 601)]

# Late-arriving: October orders that only reach us in the November file
november += [order(n, date(2026, 10, 25), 7) for n in range(601, 613)]

# Updates: October orders that were pending and are now completed
pending = [r for r in october if r[6] == "Pending"][:15]
november += [r[:6] + ["Completed"] for r in pending]

# Missing customers, invalid quantities and an unknown product
for r in october[10:15]:
    r[2] = ""
for r in october[50:54]:
    r[4] = 0
for r in november[20:23]:
    r[4] = -1
for r in november[80:82]:
    r[3] = "P99"

# Exact duplicates
october += [list(r) for r in october[100:108]]
november += [list(r) for r in november[150:160]]

random.shuffle(october)
random.shuffle(november)

# Schema drift: the November file has an extra column
november = [r + [random.choice(["Store", "Online"])] for r in november]

columns = ["order_id", "order_date", "customer_id", "product_id", "quantity", "unit_price", "status"]
write("customers.csv", ["customer_id", "customer_name", "city", "segment"], customers)
write("products.csv", ["product_id", "product_name", "category", "list_price"], products)
write("orders_2026_10.csv", columns, october)
write("orders_2026_11.csv", columns + ["channel"], november)

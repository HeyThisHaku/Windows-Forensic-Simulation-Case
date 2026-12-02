import csv
import os
import random
import sqlite3
from datetime import datetime, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), "lajutiket.db")
CSV_EXPORT_PATH = os.path.join(os.path.dirname(__file__), "tiket-transaction.csv")

# 10 Embezzled Failed Booking Codes (NOT returned to vendor)
EMBEZZLED_TRANSACTIONS = [
    {
        "tx_id": "LT-20261104-0041",
        "date": "2026-11-04 09:14:22",
        "booking_code": "GA9K4M",
        "category": "Flight",
        "vendor": "Garuda Indonesia",
        "route_or_item": "CGK - DPS (GA-408 Business/Eco Flex)",
        "passenger_name": "Budi Santoso (Hold-Corp)",
        "amount_idr": 2450000,
        "payment_status": "Failed",
        "failure_reason": "VA Payment Timeout (Gateway 504)",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
    {
        "tx_id": "LT-20261107-0083",
        "date": "2026-11-07 14:32:10",
        "booking_code": "JT7P2X",
        "category": "Flight",
        "vendor": "Lion Air",
        "route_or_item": "CGK - SUB (JT-692)",
        "passenger_name": "Siti Rahmawati",
        "amount_idr": 1180000,
        "payment_status": "Failed",
        "failure_reason": "Card 3DS Declined After PNR Issue",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
    {
        "tx_id": "LT-20261110-0112",
        "date": "2026-11-10 11:05:49",
        "booking_code": "QG3N8W",
        "category": "Flight",
        "vendor": "Citilink",
        "route_or_item": "CGK - KNO (QG-834)",
        "passenger_name": "Agus Hermawan",
        "amount_idr": 1620000,
        "payment_status": "Failed",
        "failure_reason": "QRIS Expired Before Settlement",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
    {
        "tx_id": "LT-20261112-0139",
        "date": "2026-11-12 16:48:03",
        "booking_code": "KAI8841Z",
        "category": "Train",
        "vendor": "PT KAI",
        "route_or_item": "GMR - BD (Argo Parahyangan Luxury)",
        "passenger_name": "Dewi Lestari",
        "amount_idr": 650000,
        "payment_status": "Failed",
        "failure_reason": "E-Wallet Callback Timeout",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
    {
        "tx_id": "LT-20261115-0167",
        "date": "2026-11-15 10:21:55",
        "booking_code": "ID5V6R",
        "category": "Flight",
        "vendor": "Batik Air",
        "route_or_item": "CGK - UPG (ID-6282)",
        "passenger_name": "Fajar Nugroho",
        "amount_idr": 2150000,
        "payment_status": "Failed",
        "failure_reason": "VA Payment Timeout (Gateway 504)",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
    {
        "tx_id": "LT-20261118-0194",
        "date": "2026-11-18 13:55:19",
        "booking_code": "GA2L9T",
        "category": "Flight",
        "vendor": "Garuda Indonesia",
        "route_or_item": "SUB - SIN (GA-854 Intl)",
        "passenger_name": "Wulan Dari",
        "amount_idr": 3850000,
        "payment_status": "Failed",
        "failure_reason": "Bank Transfer Mismatch",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
    {
        "tx_id": "LT-20261121-0221",
        "date": "2026-11-21 08:40:12",
        "booking_code": "KAI9032M",
        "category": "Train",
        "vendor": "PT KAI",
        "route_or_item": "GMR - YK (Taksaka Executive)",
        "passenger_name": "Eko Prasetyo",
        "amount_idr": 780000,
        "payment_status": "Failed",
        "failure_reason": "QRIS Expired Before Settlement",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
    {
        "tx_id": "LT-20261124-0248",
        "date": "2026-11-24 15:12:44",
        "booking_code": "VCH-HTL-7741",
        "category": "Voucher",
        "vendor": "Marriott Voucher ID",
        "route_or_item": "Bali Courtyard Resort 2-Night Deluxe",
        "passenger_name": "Rina Oktaviani",
        "amount_idr": 4200000,
        "payment_status": "Failed",
        "failure_reason": "Card 3DS Declined After PNR Issue",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
    {
        "tx_id": "LT-20261126-0269",
        "date": "2026-11-26 17:09:31",
        "booking_code": "QZ6H1C",
        "category": "Flight",
        "vendor": "AirAsia",
        "route_or_item": "CGK - KUL (QZ-204)",
        "passenger_name": "Hendra Gunawan",
        "amount_idr": 1940000,
        "payment_status": "Failed",
        "failure_reason": "E-Wallet Callback Timeout",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
    {
        "tx_id": "LT-20261128-0288",
        "date": "2026-11-28 19:27:08",
        "booking_code": "VCH-TRV-8819",
        "category": "Voucher",
        "vendor": "LajuTiket Corp Voucher",
        "route_or_item": "Corporate Multi-Route Travel Pass 5M",
        "passenger_name": "PT Karya Mandiri (Hold)",
        "amount_idr": 5000000,
        "payment_status": "Failed",
        "failure_reason": "VA Payment Timeout (Gateway 504)",
        "handled_by": "Luqman Hakim",
        "returned_to_vendor": 0,
        "return_ref": None,
        "return_date": None,
        "return_notes": "Pending manual release",
    },
]

FIRST_NAMES = [
    "Adi", "Bambang", "Citra", "Dian", "Endah", "Faisal", "Gita", "Hadi",
    "Indra", "Joko", "Kartika", "Laras", "Maulana", "Nadia", "Oki", "Putri",
    "Qori", "Rama", "Sari", "Taufik", "Umar", "Vina", "Wahyu", "Yanti", "Zaki",
    "Andi", "Bella", "Cahyo", "Dina", "Erik", "Fitri", "Galih", "Hana", "Ivan",
]
LAST_NAMES = [
    "Pratama", "Wijaya", "Kusuma", "Santoso", "Saputra", "Lestari", "Hidayat",
    "Nugroho", "Permana", "Rahayu", "Setiawan", "Wibowo", "Siregar", "Halim",
    "Utami", "Kurniawan", "Susanto", "Purnama", "Sari", "Anggraini",
]

FLIGHT_VENDORS = [
    ("Garuda Indonesia", "GA", ["CGK - DPS", "CGK - SUB", "CGK - SIN", "CGK - KNO", "SUB - DPS"], (1450000, 3900000)),
    ("Lion Air", "JT", ["CGK - SUB", "CGK - KNO", "CGK - UPG", "SUB - BPN", "CGK - PDG"], (820000, 1750000)),
    ("Citilink", "QG", ["CGK - DPS", "CGK - KNO", "CGK - YIA", "HLP - SUB", "CGK - PLM"], (900000, 1850000)),
    ("Batik Air", "ID", ["CGK - UPG", "CGK - DPS", "CGK - MDC", "HLP - DPS", "CGK - BTH"], (1200000, 2600000)),
    ("AirAsia", "QZ", ["CGK - KUL", "CGK - SIN", "DPS - PER", "KNO - PEN", "SUB - KUL"], (1100000, 2400000)),
]
TRAIN_VENDORS = [
    ("PT KAI", "KAI", [
        "GMR - BD (Argo Parahyangan)",
        "GMR - YK (Taksaka Executive)",
        "GMR - SBI (Argo Bromo Anggrek)",
        "PSE - SLO (Bengawan)",
        "BD - SGU (Argo Wilis)",
    ], (280000, 950000)),
]
VOUCHER_VENDORS = [
    ("Marriott Voucher ID", "VCH-HTL-", ["Jakarta JW Marriott 1N", "Bali Courtyard 2N", "Bandung Sheraton 1N"], (1500000, 4500000)),
    ("LajuTiket Corp Voucher", "VCH-TRV-", ["Travel Pass 1M", "Travel Pass 2.5M", "Airport Lounge Bundle"], (500000, 2500000)),
]
FAIL_REASONS = [
    "VA Payment Timeout (Gateway 504)",
    "QRIS Expired Before Settlement",
    "Card 3DS Declined After PNR Issue",
    "E-Wallet Callback Timeout",
    "Bank Transfer Mismatch",
]


def _gen_booking_code(rng: random.Random, prefix: str, used: set) -> str:
    chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    while True:
        if prefix.startswith("VCH-"):
            code = f"{prefix}{rng.randint(1000, 9999)}"
        elif prefix == "KAI":
            code = f"KAI{rng.randint(1000, 9999)}{rng.choice('ABCDEFGHJKLMNPQRSTUVWXYZ')}"
        else:
            code = f"{prefix}{''.join(rng.choices(chars, k=4))}"
        if code not in used:
            used.add(code)
            return code


def seed_database():
    rng = random.Random(20261130)
    used_codes = {tx["booking_code"] for tx in EMBEZZLED_TRANSACTIONS}
    used_tx_ids = {tx["tx_id"] for tx in EMBEZZLED_TRANSACTIONS}
    embezzled_by_idx = {
        11: EMBEZZLED_TRANSACTIONS[0],
        38: EMBEZZLED_TRANSACTIONS[1],
        69: EMBEZZLED_TRANSACTIONS[2],
        94: EMBEZZLED_TRANSACTIONS[3],
        125: EMBEZZLED_TRANSACTIONS[4],
        158: EMBEZZLED_TRANSACTIONS[5],
        191: EMBEZZLED_TRANSACTIONS[6],
        227: EMBEZZLED_TRANSACTIONS[7],
        259: EMBEZZLED_TRANSACTIONS[8],
        286: EMBEZZLED_TRANSACTIONS[9],
    }

    # Build 300 transactions total:
    # 175 Success + 125 Failed (115 Returned + 10 Embezzled/Unreturned)
    # Total non-embezzled = 290 -> 175 Success + 115 Failed (Returned)
    statuses = ["Success"] * 175 + ["Failed"] * 115
    rng.shuffle(statuses)

    all_rows = []
    start_dt = datetime(2026, 11, 1, 8, 0, 0)
    non_emb_ptr = 0

    for idx in range(1, 301):
        if idx in embezzled_by_idx:
            all_rows.append(embezzled_by_idx[idx])
            continue

        status = statuses[non_emb_ptr]
        non_emb_ptr += 1

        # Spread timestamps across Nov 1 - Nov 30, 2026
        day_offset = int((idx - 1) * 29 / 299)
        dt = start_dt + timedelta(
            days=day_offset,
            hours=rng.randint(0, 12),
            minutes=rng.randint(0, 59),
            seconds=rng.randint(0, 59),
        )
        cat_roll = rng.random()
        if cat_roll < 0.65:
            category = "Flight"
            vendor, prefix, routes, price_range = rng.choice(FLIGHT_VENDORS)
        elif cat_roll < 0.85:
            category = "Train"
            vendor, prefix, routes, price_range = rng.choice(TRAIN_VENDORS)
        else:
            category = "Voucher"
            vendor, prefix, routes, price_range = rng.choice(VOUCHER_VENDORS)

        booking_code = _gen_booking_code(rng, prefix, used_codes)
        route = rng.choice(routes)
        passenger = f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}"
        amount = rng.randrange(price_range[0], price_range[1], 10000)
        tx_num = idx
        tx_id = f"LT-{dt.strftime('%Y%m%d')}-{tx_num:04d}"
        while tx_id in used_tx_ids:
            tx_num += 1
            tx_id = f"LT-{dt.strftime('%Y%m%d')}-{tx_num:04d}"
        used_tx_ids.add(tx_id)

        if status == "Success":
            fail_reason = "-"
            returned = 0
            ret_ref = None
            ret_date = None
            ret_notes = None
        else:
            fail_reason = rng.choice(FAIL_REASONS)
            returned = 1
            ret_dt = dt + timedelta(hours=rng.randint(1, 6), minutes=rng.randint(5, 45))
            ret_ref = f"RTV-{dt.strftime('%m%d')}-{rng.randint(10000, 99999)}"
            ret_date = ret_dt.strftime("%Y-%m-%d %H:%M:%S")
            ret_notes = f"PNR {booking_code} released back to {vendor} inventory"

        all_rows.append({
            "tx_id": tx_id,
            "date": dt.strftime("%Y-%m-%d %H:%M:%S"),
            "booking_code": booking_code,
            "category": category,
            "vendor": vendor,
            "route_or_item": route,
            "passenger_name": passenger,
            "amount_idr": amount,
            "payment_status": status,
            "failure_reason": fail_reason,
            "handled_by": "Luqman Hakim" if rng.random() < 0.82 else "Salsa Amelia",
            "returned_to_vendor": returned,
            "return_ref": ret_ref,
            "return_date": ret_date,
            "return_notes": ret_notes,
        })

    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tx_id TEXT UNIQUE NOT NULL,
            date TEXT NOT NULL,
            booking_code TEXT UNIQUE NOT NULL,
            category TEXT NOT NULL,
            vendor TEXT NOT NULL,
            route_or_item TEXT NOT NULL,
            passenger_name TEXT NOT NULL,
            amount_idr INTEGER NOT NULL,
            payment_status TEXT NOT NULL,
            failure_reason TEXT NOT NULL,
            handled_by TEXT NOT NULL,
            returned_to_vendor INTEGER NOT NULL DEFAULT 0,
            return_ref TEXT,
            return_date TEXT,
            return_notes TEXT
        )
    """)
    cur.execute("""
        CREATE TABLE audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            actor TEXT NOT NULL,
            action TEXT NOT NULL,
            details TEXT NOT NULL,
            ip_address TEXT NOT NULL
        )
    """)

    for row in all_rows:
        cur.execute("""
            INSERT INTO transactions (
                tx_id, date, booking_code, category, vendor, route_or_item,
                passenger_name, amount_idr, payment_status, failure_reason,
                handled_by, returned_to_vendor, return_ref, return_date, return_notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            row["tx_id"], row["date"], row["booking_code"], row["category"],
            row["vendor"], row["route_or_item"], row["passenger_name"],
            row["amount_idr"], row["payment_status"], row["failure_reason"],
            row["handled_by"], row["returned_to_vendor"], row["return_ref"],
            row["return_date"], row["return_notes"],
        ))

    audit_entries = [
        ("2026-11-29 09:02:14", "luqman@lajutiket.com", "LOGIN", "Successful portal login (Workstation: DESKTOP-LUQMAN)", "192.168.92.128"),
        ("2026-11-29 09:15:40", "luqman@lajutiket.com", "VENDOR_RETURN_BATCH", "Submitted 14 failed booking codes to airline/KAI vendor queue", "192.168.92.128"),
        ("2026-11-30 16:41:09", "luqman@lajutiket.com", "EXPORT_CSV", "Exported tiket-transaction.csv (300 rows, Filter: ALL Nov 2026)", "192.168.92.128"),
        ("2026-11-30 16:45:22", "luqman@lajutiket.com", "VENDOR_RETURN_VIEW", "Opened Failed Transactions Return Queue (115 Returned / 10 Pending)", "192.168.92.128"),
        ("2026-12-01 10:12:03", "audit@lajutiket.com", "RECONCILE_FLAG", "Automated nightly check detected 10 Failed PNRs still ACTIVE at vendor", "10.10.2.15"),
    ]
    cur.executemany(
        "INSERT INTO audit_logs (timestamp, actor, action, details, ip_address) VALUES (?, ?, ?, ?, ?)",
        audit_entries,
    )
    conn.commit()
    conn.close()

    # Write tiket-transaction.csv matching what Luqman exported
    with open(CSV_EXPORT_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "transaction_id", "transaction_date", "booking_code", "category",
            "vendor", "route_or_item", "passenger_name", "amount_idr",
            "payment_status", "failure_reason", "handled_by"
        ])
        for row in all_rows:
            writer.writerow([
                row["tx_id"], row["date"], row["booking_code"], row["category"],
                row["vendor"], row["route_or_item"], row["passenger_name"],
                row["amount_idr"], row["payment_status"], row["failure_reason"],
                row["handled_by"]
            ])

    failed_count = sum(1 for r in all_rows if r["payment_status"] == "Failed")
    returned_count = sum(1 for r in all_rows if r["payment_status"] == "Failed" and r["returned_to_vendor"] == 1)
    unreturned_count = sum(1 for r in all_rows if r["payment_status"] == "Failed" and r["returned_to_vendor"] == 0)
    print(f"Seeded {len(all_rows)} transactions | Failed: {failed_count} | Returned: {returned_count} | Unreturned: {unreturned_count}")


if __name__ == "__main__":
    seed_database()

import hashlib
import os
import sqlite3
import uuid
from datetime import datetime, timezone, timedelta

DB_PATH = r"C:\Users\Naka\.gemini\antigravity\brain\bd3d84f8-2a84-4b68-b0d2-a593e24fe188\scratch\ChromeHistory.sqlite"
CSV_PATH = r"d:\VM-Forensic\lajutiket_web\tiket-transaction.csv"

WIB = timezone(timedelta(hours=7))
WEBKIT_EPOCH = datetime(1601, 1, 1, tzinfo=timezone.utc)


def to_webkit_us(local_dt_str: str) -> int:
    dt = datetime.strptime(local_dt_str, "%Y-%m-%d %H:%M:%S").replace(tzinfo=WIB).astimezone(timezone.utc)
    return int((dt - WEBKIT_EPOCH).total_seconds() * 1_000_000)


def main():
    with open(CSV_PATH, "rb") as f:
        csv_bytes = f.read()
    csv_size = len(csv_bytes)
    csv_sha256 = hashlib.sha256(csv_bytes).digest()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DELETE FROM downloads_url_chains")
    cur.execute("DELETE FROM downloads")
    cur.execute("DELETE FROM visits")
    cur.execute("DELETE FROM urls")

    url_entries = [
        (1, "http://lajutiket.com/login", "Sign In — LajuTiket Admin Portal", 4, 2, "2026-11-30 16:38:10"),
        (2, "http://lajutiket.com/dashboard", "Operations Overview — LajuTiket Admin Portal", 5, 1, "2026-11-30 16:39:02"),
        (3, "http://lajutiket.com/transactions", "Ticket Transactions — LajuTiket Admin Portal", 6, 0, "2026-11-30 16:40:44"),
        (4, "http://lajutiket.com/transactions?status=Failed", "Ticket Transactions — LajuTiket Admin Portal", 4, 0, "2026-11-30 16:40:58"),
        (5, "http://lajutiket.com/export/tiket-transaction.csv", "http://lajutiket.com/export/tiket-transaction.csv", 1, 0, "2026-11-30 16:41:09"),
        (6, "http://lajutiket.com/vendor-return", "Failed Booking Return Portal — LajuTiket Admin Portal", 7, 0, "2026-11-30 16:45:22"),
        (7, "http://lajutiket.com/vendor-return?filter=pending", "Failed Booking Return Portal — LajuTiket Admin Portal", 3, 0, "2026-11-30 16:46:15"),
        (8, "http://lajutiket.com/audit-log", "System Audit Log — LajuTiket Admin Portal", 2, 0, "2026-11-30 16:48:03"),
    ]

    for uid, url, title, vcount, tcount, dt_str in url_entries:
        cur.execute(
            "INSERT INTO urls (id, url, title, visit_count, typed_count, last_visit_time, hidden) VALUES (?, ?, ?, ?, ?, ?, 0)",
            (uid, url, title, vcount, tcount, to_webkit_us(dt_str)),
        )

    visit_entries = [
        (1, 1, "2026-11-29 09:02:14", 0, 805306368, 45_000_000),
        (2, 2, "2026-11-29 09:02:30", 1, 805306368, 120_000_000),
        (3, 6, "2026-11-29 09:15:40", 2, 805306368, 340_000_000),
        (4, 1, "2026-11-30 16:38:10", 0, 805306368, 30_000_000),
        (5, 2, "2026-11-30 16:39:02", 4, 805306368, 85_000_000),
        (6, 3, "2026-11-30 16:40:44", 5, 805306368, 14_000_000),
        (7, 4, "2026-11-30 16:40:58", 6, 805306368, 11_000_000),
        (8, 5, "2026-11-30 16:41:09", 7, 805306369, 2_000_000),
        (9, 6, "2026-11-30 16:45:22", 7, 805306368, 53_000_000),
        (10, 7, "2026-11-30 16:46:15", 9, 805306368, 95_000_000),
        (11, 8, "2026-11-30 16:48:03", 10, 805306368, 40_000_000),
    ]

    for vid, uid, dt_str, from_v, trans, dur in visit_entries:
        cur.execute(
            """INSERT INTO visits (
                id, url, visit_time, from_visit, external_referrer_url, transition,
                segment_id, visit_duration, incremented_omnibox_typed_score, opener_visit,
                is_known_to_sync, consider_for_ntp_most_visited, visited_link_id
            ) VALUES (?, ?, ?, ?, '', ?, 0, ?, 0, 0, 0, 1, 0)""",
            (vid, uid, to_webkit_us(dt_str), from_v, trans, dur),
        )

    dl_start = to_webkit_us("2026-11-30 16:41:09")
    dl_end = to_webkit_us("2026-11-30 16:41:10")
    dl_guid = str(uuid.uuid4())
    target_path = r"C:\Users\Luqman\Downloads\tiket-transaction.csv"
    cur.execute(
        """INSERT INTO downloads (
            id, guid, current_path, target_path, start_time, received_bytes, total_bytes,
            state, danger_type, interrupt_reason, hash, end_time, opened, last_access_time,
            transient, referrer, site_url, embedder_download_data, tab_url, tab_referrer_url,
            http_method, by_ext_id, by_ext_name, by_web_app_id, etag, last_modified,
            mime_type, original_mime_type
        ) VALUES (?, ?, ?, ?, ?, ?, ?, 1, 0, 0, ?, ?, 1, ?, 0, ?, ?, '', ?, ?, 'GET', '', '', '', '', '', 'text/csv', 'text/csv')""",
        (
            1, dl_guid, target_path, target_path, dl_start, csv_size, csv_size,
            csv_sha256, dl_end, dl_end,
            "http://lajutiket.com/transactions?status=Failed",
            "http://lajutiket.com",
            "http://lajutiket.com/transactions?status=Failed",
            "http://lajutiket.com/transactions",
        ),
    )
    cur.execute(
        "INSERT INTO downloads_url_chains (id, chain_index, url) VALUES (1, 0, ?)",
        ("http://lajutiket.com/export/tiket-transaction.csv",),
    )

    conn.commit()
    print("URLS:", cur.execute("SELECT url, visit_count FROM urls").fetchall())
    print("DOWNLOADS:", cur.execute("SELECT target_path, total_bytes, tab_url FROM downloads").fetchall())
    conn.close()


if __name__ == "__main__":
    main()

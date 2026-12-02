import csv
import os
from PIL import Image, ImageDraw, ImageFont

BASE = r"C:\Users\Naka\.gemini\antigravity\brain\bd3d84f8-2a84-4b68-b0d2-a593e24fe188\scratch\assets"
CHAT_DIR = os.path.join(BASE, "tmp_log", "chat")
CLIENT_DIR = os.path.join(BASE, "tmp_log", "client")
RECYCLE_DIR = os.path.join(BASE, "recycle_bin")

os.makedirs(CHAT_DIR, exist_ok=True)
os.makedirs(CLIENT_DIR, exist_ok=True)
os.makedirs(RECYCLE_DIR, exist_ok=True)

CLIENTS = [
    {
        "client_id": "CL-001",
        "full_name": "Marcus Vance",
        "alias": "@marcus_v99",
        "phone": "+62 811-9482-3310",
        "email": "marcus.vance.id@proton.me",
        "address": "Jl. Senopati No. 48, Kebayoran Baru",
        "city": "Jakarta Selatan, DKI Jakarta 12190",
        "ktp": "3174071204890003",
        "bank": "BCA",
        "account": "5410992831",
        "total_orders": 2,
        "notes": "VIP repeat buyer; prefers Garuda & corp travel passes",
    },
    {
        "client_id": "CL-002",
        "full_name": "Elena Rostova",
        "alias": "@elena_rst",
        "phone": "+62 812-8834-7712",
        "email": "elena.rostova.bali@gmail.com",
        "address": "Jl. Pantai Berawa Gang Anggrek No. 12, Canggu",
        "city": "Badung, Bali 80361",
        "ktp": "5103054409920001",
        "bank": "Mandiri",
        "account": "1450019283741",
        "total_orders": 1,
        "notes": "Paid via Mandiri transfer; quick confirmation",
    },
    {
        "client_id": "CL-003",
        "full_name": "Daniel K. Tan",
        "alias": "@dk_tan88",
        "phone": "+62 813-7022-5190",
        "email": "daniel.tan@medantrade.co.id",
        "address": "Komplek Cemara Asri Blok L No. 19",
        "city": "Medan, Sumatera Utara 20371",
        "ktp": "1271041806880005",
        "bank": "BCA",
        "account": "0228819402",
        "total_orders": 1,
        "notes": "CGK-KNO route regular",
    },
    {
        "client_id": "CL-004",
        "full_name": "Sophia Hartono",
        "alias": "@sophia_hr",
        "phone": "+62 817-6541-2209",
        "email": "sophia.hartono@yahoo.com",
        "address": "Jl. Dago Pakar Barat No. 7, Cimenyan",
        "city": "Bandung, Jawa Barat 40198",
        "ktp": "3273015511940002",
        "bank": "BNI",
        "account": "0891127345",
        "total_orders": 1,
        "notes": "Requested KAI Luxury ticket",
    },
    {
        "client_id": "CL-005",
        "full_name": "Rizky Pratama",
        "alias": "@rizky_p07",
        "phone": "+62 852-4190-8834",
        "email": "rizky.pratama07@gmail.com",
        "address": "Jl. Pettarani Blok C No. 31, Panakkukang",
        "city": "Makassar, Sulawesi Selatan 90231",
        "ktp": "7371092203910004",
        "bank": "BRI",
        "account": "005401089221503",
        "total_orders": 1,
        "notes": "Sent receipt via chat; Batik Air CGK-UPG",
    },
    {
        "client_id": "CL-006",
        "full_name": "Amanda Chen",
        "alias": "@amanda_c_sg",
        "phone": "+62 818-0923-4451",
        "email": "amanda.chen@outlook.com",
        "address": "Pakuwon City Cluster San Diego M3-14",
        "city": "Surabaya, Jawa Timur 60112",
        "ktp": "3578046108950007",
        "bank": "BCA",
        "account": "4640192834",
        "total_orders": 1,
        "notes": "International SUB-SIN Garuda discount",
    },
    {
        "client_id": "CL-007",
        "full_name": "Hendrawan Wijaya",
        "alias": "@hendra_wj",
        "phone": "+62 812-2790-1188",
        "email": "hendrawan.w@jogjatech.id",
        "address": "Jl. Kaliurang KM 7.5, Sleman",
        "city": "Yogyakarta, DIY 55281",
        "ktp": "3404071901860002",
        "bank": "Mandiri",
        "account": "1370088412095",
        "total_orders": 1,
        "notes": "Taksaka Executive train",
    },
    {
        "client_id": "CL-008",
        "full_name": "Kevin Alverio",
        "alias": "@kev_alverio",
        "phone": "+62 811-1844-9023",
        "email": "kevin.alverio@gmail.com",
        "address": "Apartemen Green Bay Pluit Tower C Lt. 18",
        "city": "Jakarta Utara, DKI Jakarta 14450",
        "ktp": "3172010907930006",
        "bank": "BCA",
        "account": "2170948120",
        "total_orders": 1,
        "notes": "Purchased Marriott Bali voucher; BCA receipt archived",
    },
    {
        "client_id": "CL-009",
        "full_name": "Nadia Kusuma",
        "alias": "@nadiaksm",
        "phone": "+62 819-3302-6741",
        "email": "nadia.kusuma@icloud.com",
        "address": "Jl. Kemang Timur No. 22B, Mampang Prapatan",
        "city": "Jakarta Selatan, DKI Jakarta 12730",
        "ktp": "3174036812960001",
        "bank": "BCA",
        "account": "6041882910",
        "total_orders": 1,
        "notes": "AirAsia CGK-KUL promo",
    },
]

ORDERS = [
    ("ORD-901", "2026-11-04", "CL-001", "Marcus Vance", "GA9K4M", "Garuda Indonesia", "CGK - DPS (GA-408)", 2450000, 1450000, "BCA Transfer", "none", "Delivered & Used"),
    ("ORD-902", "2026-11-07", "CL-002", "Elena Rostova", "JT7P2X", "Lion Air", "CGK - SUB (JT-692)", 1180000, 700000, "Mandiri Transfer", "none", "Delivered & Used"),
    ("ORD-903", "2026-11-10", "CL-003", "Daniel K. Tan", "QG3N8W", "Citilink", "CGK - KNO (QG-834)", 1620000, 950000, "BCA Transfer", "none", "Delivered & Used"),
    ("ORD-904", "2026-11-12", "CL-004", "Sophia Hartono", "KAI8841Z", "PT KAI", "GMR - BD (Argo Parahyangan Luxury)", 650000, 400000, "BNI Transfer", "none", "Delivered & Used"),
    ("ORD-905", "2026-11-15", "CL-005", "Rizky Pratama", "ID5V6R", "Batik Air", "CGK - UPG (ID-6282)", 2150000, 1250000, "BRI Transfer", "none", "Delivered & Used"),
    ("ORD-906", "2026-11-18", "CL-006", "Amanda Chen", "GA2L9T", "Garuda Indonesia", "SUB - SIN (GA-854 Intl)", 3850000, 2300000, "BCA Transfer", "none", "Delivered & Used"),
    ("ORD-907", "2026-11-21", "CL-007", "Hendrawan Wijaya", "KAI9032M", "PT KAI", "GMR - YK (Taksaka Executive)", 780000, 480000, "Mandiri Transfer", "none", "Delivered & Used"),
    ("ORD-908", "2026-11-24", "CL-008", "Kevin Alverio", "VCH-HTL-7741", "Marriott Voucher ID", "Bali Courtyard Resort 2N", 4200000, 2500000, "BCA Transfer", "Bukti_Transfer_BCA_Kevin_Alverio.png", "Delivered & Used"),
    ("ORD-909", "2026-11-26", "CL-009", "Nadia Kusuma", "QZ6H1C", "AirAsia", "CGK - KUL (QZ-204)", 1940000, 1150000, "BCA Transfer", "none", "Delivered & Used"),
    ("ORD-910", "2026-11-28", "CL-001", "Marcus Vance", "VCH-TRV-8819", "LajuTiket Corp Voucher", "Corporate Travel Pass 5M", 5000000, 3000000, "BCA Transfer", "none", "Delivered & Used"),
]

CHATS = [
    ("chat_20261104_marcus_vance.txt", """[SESSION ID: MRZ-CHAT-20261104-01]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Marcus Vance (@marcus_v99)]

[2026-11-04 10:02:11] @marcus_v99: Hey MrZ1nx, do you have any discounted Jakarta to Bali flights for this week?
[2026-11-04 10:03:04] MrZ1nx: Morning Marcus. Yes, just pulled a fresh Garuda CGK-DPS PNR from the failed-payment queue. Retail is IDR 2,450,000. Yours for IDR 1,450,000.
[2026-11-04 10:04:19] @marcus_v99: Is the booking code guaranteed live at the airline check-in counter?
[2026-11-04 10:05:02] MrZ1nx: 100% live. The payment timed out on the agency gateway so I did not submit the vendor return request. PNR stays active in Garuda GDS.
[2026-11-04 10:06:45] @marcus_v99: Awesome, sending IDR 1,450,000 to your BCA account 5210884192 (Luqman Hakim) right now.
[2026-11-04 10:09:12] @marcus_v99: Transfer completed. Please send the code.
[2026-11-04 10:10:05] MrZ1nx: Confirmed received. Your booking code is GA9K4M (GA-408 CGK-DPS). Do not mention MrZ1nx at the counter.
"""),
    ("chat_20261107_elena_rostova.txt", """[SESSION ID: MRZ-CHAT-20261107-02]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Elena Rostova (@elena_rst)]

[2026-11-07 15:11:03] @elena_rst: Hi MrZ1nx, need a cheap Lion Air ticket Jakarta to Surabaya ASAP.
[2026-11-07 15:12:40] MrZ1nx: Got one ready: JT-692 CGK-SUB. Official price is IDR 1,180,000. Special store rate IDR 700,000.
[2026-11-07 15:13:55] @elena_rst: Deal! Same BCA account under Luqman Hakim?
[2026-11-07 15:14:28] MrZ1nx: Yes, BCA 5210884192 a/n Luqman Hakim.
[2026-11-07 15:17:44] @elena_rst: Sent IDR 700,000 from my Mandiri account.
[2026-11-07 15:18:30] MrZ1nx: Payment verified. Booking code: JT7P2X. Safe flight!
"""),
    ("chat_20261110_daniel_tan.txt", """[SESSION ID: MRZ-CHAT-20261110-03]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Daniel K. Tan (@dk_tan88)]

[2026-11-10 11:40:12] @dk_tan88: Bro, got Citilink CGK-KNO under 1 million?
[2026-11-10 11:41:09] MrZ1nx: You are in luck. Just held back a Citilink QG-834 seat from vendor release. IDR 950,000 net (normal 1.62M).
[2026-11-10 11:43:21] @dk_tan88: Nice, transferring 950k to BCA 5210884192 now.
[2026-11-10 11:46:02] @dk_tan88: Done bro, check your m-BCA.
[2026-11-10 11:47:15] MrZ1nx: Received. PNR is QG3N8W. Keep it lowkey.
"""),
    ("chat_20261112_sophia_hartono.txt", """[SESSION ID: MRZ-CHAT-20261112-04]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Sophia Hartono (@sophia_hr)]

[2026-11-12 17:15:30] @sophia_hr: Hello MrZ1nx, do you also sell KAI train tickets? Looking for Argo Parahyangan Luxury.
[2026-11-12 17:16:12] MrZ1nx: Yes, Gambir to Bandung Luxury class available. Normal price IDR 650,000, my price IDR 400,000.
[2026-11-12 17:18:05] @sophia_hr: Great! Sending IDR 400,000 to Luqman Hakim BCA 5210884192.
[2026-11-12 17:20:49] @sophia_hr: Transferred.
[2026-11-12 17:21:18] MrZ1nx: Confirmed. Your KAI booking code is KAI8841Z. Print your boarding pass at Gambir kiosk.
"""),
    ("chat_20261115_rizky_pratama.txt", """[SESSION ID: MRZ-CHAT-20261115-05]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Rizky Pratama (@rizky_p07)]

[2026-11-15 11:05:14] @rizky_p07: Need Batik Air Jakarta to Makassar today/tomorrow if available.
[2026-11-15 11:06:08] MrZ1nx: Have ID-6282 CGK-UPG. Agency list price 2,150,000, take it for 1,250,000.
[2026-11-15 11:08:50] @rizky_p07: Sent 1,250,000 via BRI to BCA 5210884192 (Luqman Hakim).
[2026-11-15 11:10:02] MrZ1nx: Got it. Your booking code is ID5V6R. Backing up client sheet to my Toshiba drive now.
"""),
    ("chat_20261118_amanda_chen.txt", """[SESSION ID: MRZ-CHAT-20261118-06]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Amanda Chen (@amanda_c_sg)]

[2026-11-18 14:22:09] @amanda_c_sg: Hi! Any international Garuda promo Surabaya to Singapore?
[2026-11-18 14:23:44] MrZ1nx: Hi Amanda. I have GA-854 SUB-SIN in my private stock. Official 3,850,000, selling at 2,300,000.
[2026-11-18 14:25:10] @amanda_c_sg: That is huge savings. Transferred 2.3M to Luqman Hakim BCA 5210884192.
[2026-11-18 14:26:33] MrZ1nx: Received! PNR is GA2L9T. Enjoy Singapore!
"""),
    ("chat_20261121_hendra_wijaya.txt", """[SESSION ID: MRZ-CHAT-20261121-07]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Hendrawan Wijaya (@hendra_wj)]

[2026-11-21 09:12:41] @hendra_wj: Morning, need Taksaka Executive GMR-YK.
[2026-11-21 09:13:19] MrZ1nx: Morning Hendra. IDR 480,000 (retail 780,000).
[2026-11-21 09:15:52] @hendra_wj: Paid IDR 480,000 to BCA 5210884192.
[2026-11-21 09:16:30] MrZ1nx: Verified. KAI booking code: KAI9032M.
"""),
    ("chat_20261124_kevin_alverio.txt", """[SESSION ID: MRZ-CHAT-20261124-08]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Kevin Alverio (@kev_alverio)]

[2026-11-24 15:55:18] @kev_alverio: Hey MrZ1nx, do you have Bali hotel vouchers?
[2026-11-24 15:56:40] MrZ1nx: Yes! Marriott Bali Courtyard Resort 2-Night Deluxe voucher. Official price IDR 4,200,000. You can have it for IDR 2,500,000.
[2026-11-24 16:01:12] @kev_alverio: Awesome, transferring via m-BCA to 5210884192 (Luqman Hakim).
[2026-11-24 16:08:55] @kev_alverio: Sent IDR 2,500,000! Attached my m-BCA transfer screenshot (Bukti_Transfer_BCA_Kevin_Alverio.png).
[2026-11-24 16:09:42] MrZ1nx: Screenshot received and confirmed. Voucher code: VCH-HTL-7741. I will wipe the screenshot from my desktop once logged.
"""),
    ("chat_20261126_nadia_kusuma.txt", """[SESSION ID: MRZ-CHAT-20261126-09]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Nadia Kusuma (@nadiaksm)]

[2026-11-26 17:45:02] @nadiaksm: Hi MrZ1nx, looking for AirAsia Jakarta to Kuala Lumpur.
[2026-11-26 17:46:19] MrZ1nx: Hi Nadia. QZ-204 CGK-KUL available for IDR 1,150,000 (normal 1,940,000).
[2026-11-26 17:49:11] @nadiaksm: Transferred 1,150,000 to Luqman Hakim BCA 5210884192.
[2026-11-26 17:50:08] MrZ1nx: Received. Booking code: QZ6H1C. Have a great trip!
"""),
    ("chat_20261128_marcus_vip_pass.txt", """[SESSION ID: MRZ-CHAT-20261128-10]
[CHANNEL: Mrz1nx.exe Encrypted Terminal Relay v2.4]
[PARTICIPANTS: MrZ1nx (Operator) <-> Marcus Vance (@marcus_v99)]

[2026-11-28 20:01:33] @marcus_v99: MrZ1nx, got any high-value travel vouchers left before month-end audit?
[2026-11-28 20:02:49] MrZ1nx: One last corporate travel pass worth IDR 5,000,000. Selling for IDR 3,000,000. Need to clear this tonight before reconciliation checks the 125 failed batch.
[2026-11-28 20:04:15] @marcus_v99: Haha alright, only 10 slipped through out of 125? Smart. Sending 3M to BCA 5210884192 now.
[2026-11-28 20:06:02] MrZ1nx: Verified. Code: VCH-TRV-8819. Deleting Mrz1nx.exe binary after tonight and moving backups to my Toshiba flash drive. Catch you next month.
"""),
]


def write_chats():
    for fname, content in CHATS:
        with open(os.path.join(CHAT_DIR, fname), "w", encoding="utf-8") as f:
            f.write(content)


def write_clients_csv():
    with open(os.path.join(CLIENT_DIR, "clients_vip_list.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "client_id", "full_name", "telegram_alias", "phone_number",
            "email", "home_address", "city", "id_card_no",
            "bank_name", "bank_account_no", "total_orders", "notes"
        ])
        for c in CLIENTS:
            w.writerow([
                c["client_id"], c["full_name"], c["alias"], c["phone"],
                c["email"], c["address"], c["city"], c["ktp"],
                c["bank"], c["account"], c["total_orders"], c["notes"]
            ])

    with open(os.path.join(CLIENT_DIR, "client_orders_nov2026.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "order_id", "order_date", "client_id", "client_name",
            "booking_code", "vendor", "route_or_item",
            "official_price_idr", "sold_price_idr", "payment_method",
            "transfer_proof_file", "status"
        ])
        for o in ORDERS:
            w.writerow(o)


def generate_transfer_screenshot():
    W, H = 540, 960
    img = Image.new("RGB", (W, H), (242, 245, 250))
    draw = ImageDraw.Draw(img)

    try:
        font_lg = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 26)
        font_md_b = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 19)
        font_md = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 18)
        font_sm = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15)
    except Exception:
        font_lg = ImageFont.load_default()
        font_md_b = font_lg
        font_md = font_lg
        font_sm = font_lg

    # Status bar + BCA Blue Header
    draw.rectangle([0, 0, W, 95], fill=(0, 61, 121))
    draw.text((24, 14), "16:08", fill=(220, 235, 255), font=font_sm)
    draw.text((430, 14), "4G   87%", fill=(220, 235, 255), font=font_sm)
    draw.text((24, 48), "m-BCA  |  Bukti Transaksi", fill=(255, 255, 255), font=font_lg)

    # White Receipt Card
    draw.rounded_rectangle([24, 120, W - 24, 830], radius=16, fill=(255, 255, 255), outline=(215, 222, 232), width=2)

    # Green Check Badge
    cx, cy = W // 2, 185
    draw.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(22, 163, 74))
    draw.line([cx - 15, cy, cx - 4, cy + 12, cx + 18, cy - 12], fill=(255, 255, 255), width=5)

    draw.text((155, 235), "m-Transfer BERHASIL", fill=(22, 163, 74), font=font_lg)
    draw.text((178, 270), "24/11/2026  16:08:41 WIB", fill=(100, 116, 139), font=font_sm)

    draw.line([48, 308, W - 48, 308], fill=(226, 232, 240), width=2)

    fields = [
        ("Nomor Referensi", "884920174451"),
        ("Rekening Sumber", "KEVIN ALVERIO - 2170948120"),
        ("Rekening Tujuan", "5210884192"),
        ("Nama Penerima", "LUQMAN HAKIM"),
        ("Bank Tujuan", "BCA (Bank Central Asia)"),
        ("Nominal Transfer", "Rp 2.500.000,00"),
        ("Biaya Admin", "Rp 0,00"),
        ("Total Debet", "Rp 2.500.000,00"),
        ("Berita / Catatan", "VCH-HTL-7741 BALI 2N"),
        ("Status", "SETTLED / BERHASIL"),
    ]

    y = 330
    for label, val in fields:
        draw.text((48, y), label, fill=(100, 116, 139), font=font_sm)
        color = (15, 23, 42)
        fnt = font_md
        if label in ("Nama Penerima", "Nominal Transfer", "Berita / Catatan"):
            fnt = font_md_b
        if label == "Status":
            color = (22, 163, 74)
            fnt = font_md_b
        draw.text((48, y + 20), val, fill=color, font=fnt)
        y += 48

    draw.text((90, 865), "Simpan resi ini sebagai bukti transaksi yang sah.", fill=(100, 116, 139), font=font_sm)

    out_path = os.path.join(RECYCLE_DIR, "Bukti_Transfer_BCA_Kevin_Alverio.png")
    img.save(out_path)
    print(f"Saved screenshot: {out_path}")


if __name__ == "__main__":
    write_chats()
    write_clients_csv()
    generate_transfer_screenshot()
    print("All forensic assets generated successfully.")

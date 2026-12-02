# Digital Forensics Investigation Answer Key — Case: PT LajuTiket Nusantara

## Section A — System & User Account Profiling

### 1. Workstation & User Accounts
- **Workstation Hostname:** `DESKTOP-C6BN43C`
- **Primary Employee Account:** `Luqman` (Member of `Administrators`, profile `C:\Users\Luqman`)
- **Secondary Alias Account:** `MrZ1nx` (Full Name: `MrZ1nx Storefront`, profile `C:\Users\MrZ1nx`, SID `S-1-5-21-2877045646-1261956500-3467404608-1003`)
- **Verification:** `Get-LocalUser` / `net user` and `C:\Users\` directory listing.

### 2. Network & Host Redirection
- **File:** `C:\Windows\System32\drivers\etc\hosts`
- **Configured Domains & Target IP:**
  - `192.168.1.25    lajutiket.com`
  - `192.168.1.25    www.lajutiket.com`
  - `192.168.1.25    admin.lajutiket.com`

---

## Section B — Web Browser & Corporate Portal Reconciliation

### 3. Browser Activity
- **Browser:** Google Chrome (`C:\Program Files\Google\Chrome\Application\chrome.exe`)
- **SQLite Database:** `C:\Users\Luqman\AppData\Local\Google\Chrome\User Data\Default\History`
- **Visited URLs (`urls` & `visits` tables, Nov 29–30, 2026):**
  - `http://lajutiket.com/login`
  - `http://lajutiket.com/dashboard`
  - `http://lajutiket.com/transactions`
  - `http://lajutiket.com/transactions?status=Failed`
  - `http://lajutiket.com/vendor-return`
  - `http://lajutiket.com/vendor-return?filter=pending`
  - `http://lajutiket.com/audit-log`
  - `http://lajutiket.com/export/tiket-transaction.csv`
- **Downloaded File (`downloads` table & `Zone.Identifier` ADS):**
  - Target Path: `C:\Users\Luqman\Downloads\tiket-transaction.csv` (`40,578` bytes)
  - Source URL: `http://lajutiket.com/export/tiket-transaction.csv`

### 4. CSV Export Analysis
- **File:** `C:\Users\Luqman\Downloads\tiket-transaction.csv`
- **Total Transactions:** **300**
- **`Success` Transactions:** **175**
- **`Failed` Transactions:** **125**

### 5. Vendor Return Discrepancy
- **Portal Page:** `http://lajutiket.com/vendor-return`
- **Returned to Vendor:** **115** out of 125 `Failed` transactions.
- **Not Returned (`Pending`):** **10** booking codes.
- **Total Official Portal Value of Unreturned Bookings:** **Rp 23,820,000**

| Tx ID | Date | Booking Code | Category | Vendor | Official Amount (IDR) |
| :--- | :--- | :--- | :--- | :--- | ---: |
| `LT-20261104-0041` | `2026-11-04 09:14:22` | `GA9K4M` | Flight | Garuda Indonesia | 2,450,000 |
| `LT-20261107-0083` | `2026-11-07 14:32:10` | `JT7P2X` | Flight | Lion Air | 1,180,000 |
| `LT-20261110-0112` | `2026-11-10 11:05:49` | `QG3N8W` | Flight | Citilink | 1,620,000 |
| `LT-20261112-0139` | `2026-11-12 16:48:03` | `KAI8841Z` | Train | PT KAI | 650,000 |
| `LT-20261115-0167` | `2026-11-15 10:21:55` | `ID5V6R` | Flight | Batik Air | 2,150,000 |
| `LT-20261118-0194` | `2026-11-18 13:55:19` | `GA2L9T` | Flight | Garuda Indonesia | 3,850,000 |
| `LT-20261121-0221` | `2026-11-21 08:40:12` | `KAI9032M` | Train | PT KAI | 780,000 |
| `LT-20261124-0248` | `2026-11-24 15:12:44` | `VCH-HTL-7741` | Voucher | Marriott Voucher ID | 4,200,000 |
| `LT-20261126-0269` | `2026-11-26 17:09:31` | `QZ6H1C` | Flight | AirAsia | 1,940,000 |
| `LT-20261128-0288` | `2026-11-28 19:27:08` | `VCH-TRV-8819` | Voucher | LajuTiket Corp Voucher | 5,000,000 |

---

## Section C — Deleted Program Execution & Prefetch Forensics

### 6. Deleted Underground Client
- **Deleted Executable Name:** `Mrz1nx.exe`
- **Execution Path (now deleted):** `C:\Users\Luqman\AppData\Local\Temp\Mrz1nx.exe`
- **Prefetch File:** `C:\Windows\Prefetch\MRZ1NX.EXE-7A6A942F.pf`
- **Prefetch Hash:** `7A6A942F`
- **Run Count & Last Run (UTC via `PECmd.exe`):** Run count `1`, Last run `2026-12-02 18:37:09 UTC`

### 7. Files Accessed by Deleted Executable
Parsing `MRZ1NX.EXE-7A6A942F.pf` with `PECmd.exe` reveals the executable accessed:
- **Directories:**
  - `\USERS\LUQMAN\APPDATA\LOCAL\TEMP\LOG\CHAT`
  - `\USERS\LUQMAN\APPDATA\LOCAL\TEMP\LOG\CLIENT`
- **Chat Log Files Referenced:**
  - `CHAT_20261104_MARCUS_VANCE.TXT`
  - `CHAT_20261107_ELENA_ROSTOVA.TXT`
  - `CHAT_20261110_DANIEL_TAN.TXT`
  - `CHAT_20261112_SOPHIA_HARTONO.TXT`
  - `CHAT_20261115_RIZKY_PRATAMA.TXT`
  - `CHAT_20261118_AMANDA_CHEN.TXT`
  - `CHAT_20261121_HENDRA_WIJAYA.TXT`
  - `CHAT_20261124_KEVIN_ALVERIO.TXT`
  - `CHAT_20261126_NADIA_KUSUMA.TXT`
  - `CHAT_20261128_MARCUS_VIP_PASS.TXT`
- **Client CSV Files Referenced:**
  - `CLIENTS_VIP_LIST.CSV`
  - `CLIENT_ORDERS_NOV2026.CSV`

---

## Section D — Temporary Logs, Clients & Financial Attribution

### 8. Underground Chat Logs
- **Location:** `C:\Users\Luqman\AppData\Local\Temp\log\chat\` (**10 `.txt` files**, English)
- **Operator Alias:** `MrZ1nx` (`@MrZ1nx_Deals` / `Mrz1nx.exe Encrypted Terminal Relay v2.4`)
- **Payment Bank Account Given to Buyers:** **BCA `5210884192`** under the name **Luqman Hakim**

### 9. Client Ledger & Illegal Revenue
- **Location:** `C:\Users\Luqman\AppData\Local\Temp\log\client\`
  - `clients_vip_list.csv`: **9 unique buyers** (`CL-001` through `CL-009`, complete with full names, Telegram aliases, phone numbers, emails, home addresses, KTP numbers, and bank accounts).
  - `client_orders_nov2026.csv`: **10 illegal ticket/voucher orders** (`ORD-901` through `ORD-910`).
- **Correlation:** All **10** `booking_code` values in `client_orders_nov2026.csv` match 1-to-1 with the **10 unreturned `Failed` booking codes** in LajuTiket (`GA9K4M`, `JT7P2X`, `QG3N8W`, `KAI8841Z`, `ID5V6R`, `GA2L9T`, `KAI9032M`, `VCH-HTL-7741`, `QZ6H1C`, `VCH-TRV-8819`).
- **Total Illegal Resale Proceeds:** **Rp 14,180,000** (`1,450,000 + 700,000 + 950,000 + 400,000 + 1,250,000 + 2,300,000 + 480,000 + 2,500,000 + 1,150,000 + 3,000,000`).

---

## Section E — Recycle Bin & Removable Media Forensics

### 10. Deleted Payment Evidence (Recycle Bin)
- **Location:** `C:\$Recycle.Bin\S-1-5-21-2877045646-1261956500-3467404608-1001\` (Luqman's SID)
- **Files:**
  - `$IRC7WCF.png` (`176` bytes — Recycle Bin metadata)
  - `$RRC7WCF.png` (`49,639` bytes — actual PNG image)
- **Original Path (from `$IRC7WCF.png`):** `C:\Users\Luqman\Pictures\Screenshots\Bukti_Transfer_BCA_Kevin_Alverio.png`
- **Receipt Details (m-BCA `m-Transfer BERHASIL`):**
  - **Reference No.:** `884920174451`
  - **Date/Time:** `24/11/2026 16:08:41 WIB`
  - **Sender:** `KEVIN ALVERIO` (`2170948120`)
  - **Recipient:** `LUQMAN HAKIM` (BCA `5210884192`)
  - **Amount:** `Rp 2.500.000,00`
  - **Note (`Berita`):** `VCH-HTL-7741 BALI 2N`
- **Cross-Reference:** Matches order `ORD-908` in `client_orders_nov2026.csv`, buyer `CL-008` (`Kevin Alverio`) in `clients_vip_list.csv`, chat log `chat_20261124_kevin_alverio.txt` (where MrZ1nx says *"I will wipe the screenshot from my desktop once logged"*), and unreturned failed transaction `LT-20261124-0248` (`VCH-HTL-7741`).

### 11. Removable USB Storage (Toshiba)
- **Brand & Model:** **TOSHIBA TransMemory** (`TOSHIBA TransMemory USB Device`)
- **Identifiers:**
  - **Vendor ID (VID):** `0930`
  - **Product ID (PID):** `6545`
  - **Serial Number:** `001CC0C60EA7EC70E5120542`
  - **Assigned Drive Letter:** `E:` (from `HKLM\SYSTEM\MountedDevices` -> `\DosDevices\E:`)
  - **Volume Label:** `TOSHIBA_USB` (from `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2\{8f4a21c0-9b11-11f1-82b4-000c294d5775}` -> `_LabelFromReg`)
- **Key Forensic Locations:**
  - `HKLM\SYSTEM\CurrentControlSet\Enum\USBSTOR\Disk&Ven_TOSHIBA&Prod_TransMemory&Rev_PMAP\001CC0C60EA7EC70E5120542&0`
  - `HKLM\SYSTEM\CurrentControlSet\Enum\USB\VID_0930&PID_6545\001CC0C60EA7EC70E5120542`
  - `HKLM\SOFTWARE\Microsoft\Windows Portable Devices\Devices\WPDBUSENUMROOT#UMB#2&37C186B&0&STORAGE#VOLUME#_??_USBSTOR#DISK&VEN_TOSHIBA&PROD_TRANSMEMORY&REV_PMAP#001CC0C60EA7EC70E5120542&0#`
  - `HKLM\SYSTEM\MountedDevices`
  - `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2\{8f4a21c0-9b11-11f1-82b4-000c294d5775}`
  - `C:\Windows\inf\setupapi.dev.log` (Install timestamp: `2026/11/28 20:09:14.218`)
- **Chat Corroboration:** Mentioned explicitly in `chat_20261115_rizky_pratama.txt` (*"Backing up client sheet to my Toshiba drive now"*) and `chat_20261128_marcus_vip_pass.txt` (*"Deleting Mrz1nx.exe binary after tonight and moving backups to my Toshiba flash drive"*).

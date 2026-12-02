# Windows Forensic Simulation Case — PT LajuTiket Nusantara

A realistic Windows 10 digital forensics simulation lab modeling an internal corporate embezzlement case at **PT LajuTiket Nusantara** (`lajutiket.com`), designed for VMware Workstation and live host-to-VM investigation.

## Scenario Summary
- **Suspect:** `Luqman` (Luqman Hakim, Ticketing Operations Staff) using alias account **`MrZ1nx`**
- **Modus Operandi:** Out of **300** corporate ticket/voucher transactions in November 2026 (`175 Success`, `125 Failed`), **125 Failed** transactions generated live vendor PNR/voucher codes requiring manual return to the airline/KAI/voucher vendor. Only **115** were returned via `http://lajutiket.com/vendor-return`, while **10 Failed booking codes** (official value **Rp 23,820,000**) were withheld and resold privately for **Rp 14,180,000** via a C-based CLI relay (`Mrz1nx.exe`) before deleting the binary.

## Repository Structure
- [`lajutiket_web/`](lajutiket_web/) — Python Flask corporate ticketing admin portal (`app.py`, `data_seed.py`, `lajutiket.db`, `tiket-transaction.csv`, `run_lajutiket.bat`)
- [`scripts/`](scripts/) — Case builder & VM provisioning scripts:
  - `Mrz1nx.c` — C terminal chat/ledger client compiled & executed in the VM to generate genuine Windows Prefetch before deletion
  - `generate_forensic_assets.py` — Generates English buyer chat logs, client CSV ledgers, and m-BCA transfer proof screenshot
  - `populate_chrome_history.py` — Populates Chrome `History` SQLite DB (`urls`, `visits`, `downloads`)
  - `provision_guest.ps1` — Provisions Windows 10 VM (`MrZ1nx` profile, RDP, `hosts`, Chrome, `%TMP%\log\`, Recycle Bin, Prefetch, Toshiba USB registry)
  - `autounattend.xml` — Unattended Windows 10 answer file
- [`artifacts/`](artifacts/) — Extracted / generated forensic artifacts (`prefetch/MRZ1NX.EXE-7A6A942F.pf`, `tmp_log/`, `recycle_bin/`, `ChromeHistory.sqlite`, `tiket-transaction.csv`)
- [`soal.md`](soal.md) — Digital Forensics Investigation Challenge Questions (English)
- [`answer.md`](answer.md) — Complete Answer Key & Cross-Artifact Correlation (English)

## Running the LajuTiket Corporate Portal (Host)
```powershell
cd lajutiket_web
pip install -r requirements.txt
python app.py
```
Then map `lajutiket.com` in the target VM's `C:\Windows\System32\drivers\etc\hosts` to the host IP (`192.168.1.25` or VMnet8 host IP).

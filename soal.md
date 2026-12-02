# Digital Forensics Investigation Challenge — Case: PT LajuTiket Nusantara

## Case Background
PT LajuTiket Nusantara suspects an internal ticketing operations employee of embezzling airline, train, and hotel/travel voucher booking codes during November 2026. According to the finance team, failed payment transactions still generate live vendor PNR/voucher codes that operations staff are required to report back to the vendor release queue so the codes are voided.

You have been given access to the suspect's Windows 10 workstation (`DESKTOP-C6BN43C`) and access to the internal corporate portal (`lajutiket.com`). Conduct a thorough digital forensic investigation and answer all questions below with supporting evidence.

---

## Investigation Questions

### Section A — System & User Account Profiling
1. **Workstation & User Accounts:** What is the primary employee username on the workstation, and what secondary local user account (used as an alias/storefront identity) was also created on the system?
2. **Network & Host Redirection:** Inspect the workstation's DNS/hosts configuration. What corporate domain is configured locally, and what IP address does it resolve to?

### Section B — Web Browser & Corporate Portal Reconciliation
3. **Browser Activity:** Identify the web browser used by the suspect and list the corporate portal URLs visited (`lajutiket.com`), along with the file downloaded from the portal.
4. **CSV Export Analysis:** Locate the exported transaction report (`tiket-transaction.csv`) on the suspect's profile.
   - How many total transactions are recorded in the export?
   - How many transactions have `payment_status = Success` versus `payment_status = Failed`?
5. **Vendor Return Discrepancy:** Cross-reference the `Failed` transactions in `tiket-transaction.csv` against the corporate **Failed Booking Return Portal** (`http://lajutiket.com/vendor-return`).
   - Out of the total `Failed` transactions, how many were properly returned to the vendor?
   - How many `Failed` booking codes were **NOT returned**? List all unreturned `booking_code` values, their vendors, and the total official value (in IDR) of those unreturned codes.

### Section C — Deleted Program Execution & Prefetch Forensics
6. **Deleted Underground Client:** Investigators suspect the employee used a custom C-based CLI chat/trading program to resell the unreturned booking codes privately before deleting the binary.
   - What was the exact filename of the deleted executable, and from which directory was it executed?
   - What Windows Prefetch artifact proves it was executed, what is its hash, and what is the last execution timestamp?
7. **Files Accessed by Deleted Executable:** Using Prefetch analysis (e.g., `PECmd.exe`), list the directories and files referenced by the deleted executable during execution.

### Section D — Temporary Logs, Clients & Financial Attribution
8. **Underground Chat Logs:** Locate the temporary chat log directory referenced by the deleted program. How many buyer chat logs exist, what alias did the suspect use inside the chats, and what bank account number and account holder name were provided to buyers for payment?
9. **Client Ledger & Illegal Revenue:** Locate the temporary client CSV directory.
   - How many unique buyers are listed in the VIP client roster?
   - Match the `booking_code` values sold in `client_orders_nov2026.csv` against the unreturned `Failed` booking codes from LajuTiket. Do they match?
   - What is the total illegal resale revenue (in IDR) collected by the suspect across those orders?

### Section E — Recycle Bin & Removable Media Forensics
10. **Deleted Payment Evidence:** Check the Windows Recycle Bin for deleted financial proof.
    - What are the `$I` and `$R` filenames and the user SID folder they reside in?
    - What was the original filename and original file path prior to deletion?
    - Based on the recovered screenshot image, identify the **reference number**, **sender name & account**, **recipient name & account**, **transfer amount**, **date/time**, and **transaction note (booking code)**—and link it to the corresponding chat log and client order.
11. **Removable USB Storage:** Examine the Windows Registry (`SYSTEM` and `NTUSER.DAT`) and PnP setup logs for evidence of an external USB storage device used to back up illicit data.
    - What is the **brand and model** of the USB device?
    - What are its **Vendor ID (VID)**, **Product ID (PID)**, **serial number**, assigned **drive letter**, and **volume label**?
    - Which chat log explicitly mentions backing up files to this USB brand?

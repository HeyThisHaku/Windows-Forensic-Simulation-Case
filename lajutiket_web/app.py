import csv
import io
import os
import sqlite3
from datetime import datetime
from flask import Flask, Response, jsonify, redirect, render_template_string, request, session, url_for

app = Flask(__name__)
app.secret_key = "lajutiket-corp-internal-secret-2026"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "lajutiket.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def format_idr(value):
    return f"Rp {value:,.0f}".replace(",", ".")


app.jinja_env.filters["idr"] = format_idr

BASE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{{ title }} — LajuTiket Admin Portal</title>
  <style>
    :root {
      --bg: #f1f5f9;
      --surface: #ffffff;
      --border: #e2e8f0;
      --text: #0f172a;
      --muted: #64748b;
      --primary: #0f4c81;
      --primary-hover: #0a365c;
      --accent: #0284c7;
      --success-bg: #dcfce7;
      --success-text: #166534;
      --danger-bg: #fee2e2;
      --danger-text: #991b1b;
      --warn-bg: #fef3c7;
      --warn-text: #92400e;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
    }
    .layout { display: flex; min-height: 100vh; }
    .sidebar {
      width: 250px;
      background: #0b1e36;
      color: #e2e8f0;
      padding: 24px 16px;
      display: flex;
      flex-direction: column;
      flex-shrink: 0;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 0 8px 20px;
      border-bottom: 1px solid rgba(255,255,255,0.1);
      margin-bottom: 20px;
    }
    .brand-logo {
      width: 36px; height: 36px;
      background: linear-gradient(135deg, #38bdf8, #0284c7);
      border-radius: 8px;
      display: flex; align-items: center; justify-content: center;
      font-weight: 800; color: #fff; font-size: 16px;
    }
    .brand-title { font-weight: 700; font-size: 16px; color: #fff; }
    .brand-sub { font-size: 11px; color: #94a3b8; }
    .nav a {
      display: block;
      padding: 10px 12px;
      border-radius: 8px;
      color: #cbd5e1;
      text-decoration: none;
      font-size: 14px;
      margin-bottom: 4px;
      transition: background 0.15s;
    }
    .nav a:hover, .nav a.active {
      background: rgba(56, 189, 248, 0.15);
      color: #ffffff;
      font-weight: 600;
    }
    .sidebar-footer {
      margin-top: auto;
      padding-top: 16px;
      border-top: 1px solid rgba(255,255,255,0.1);
      font-size: 12px;
      color: #94a3b8;
    }
    .main { flex: 1; display: flex; flex-direction: column; min-width: 0; }
    .topbar {
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      padding: 14px 28px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .topbar h1 { font-size: 18px; font-weight: 700; }
    .user-pill {
      display: flex; align-items: center; gap: 10px;
      font-size: 13px; color: var(--muted);
    }
    .user-badge {
      background: #e0f2fe; color: #0369a1;
      padding: 4px 10px; border-radius: 999px; font-weight: 600; font-size: 12px;
    }
    .content { padding: 24px 28px; max-width: 1400px; width: 100%; }
    .cards {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 16px;
      margin-bottom: 24px;
    }
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 18px 20px;
    }
    .card-label { font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }
    .card-value { font-size: 26px; font-weight: 700; margin-top: 6px; }
    .card-sub { font-size: 12px; color: var(--muted); margin-top: 4px; }
    .panel {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 20px;
      margin-bottom: 20px;
    }
    .panel-header {
      display: flex; flex-wrap: wrap; gap: 12px;
      justify-content: space-between; align-items: center;
      margin-bottom: 16px;
    }
    .btn {
      display: inline-block;
      padding: 8px 14px;
      border-radius: 7px;
      font-size: 13px;
      font-weight: 600;
      text-decoration: none;
      cursor: pointer;
      border: 1px solid transparent;
    }
    .btn-primary { background: var(--primary); color: #fff; }
    .btn-primary:hover { background: var(--primary-hover); }
    .btn-outline { background: #fff; color: var(--text); border-color: var(--border); }
    .btn-outline:hover { background: #f8fafc; }
    .btn-danger { background: #b91c1c; color: #fff; }
    .filters { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
    input[type="text"], select {
      padding: 7px 11px;
      border: 1px solid var(--border);
      border-radius: 7px;
      font-size: 13px;
      background: #fff;
    }
    table { width: 100%; border-collapse: collapse; font-size: 13px; }
    th, td {
      text-align: left;
      padding: 10px 12px;
      border-bottom: 1px solid var(--border);
      vertical-align: middle;
    }
    th {
      background: #f8fafc;
      font-size: 11px;
      text-transform: uppercase;
      color: var(--muted);
      letter-spacing: 0.04em;
    }
    tr:hover td { background: #f8fafc; }
    .badge {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
    }
    .badge-success { background: var(--success-bg); color: var(--success-text); }
    .badge-failed { background: var(--danger-bg); color: var(--danger-text); }
    .badge-warn { background: var(--warn-bg); color: var(--warn-text); }
    .mono { font-family: Consolas, "Courier New", monospace; font-weight: 600; }
    .alert {
      padding: 12px 16px;
      border-radius: 8px;
      margin-bottom: 20px;
      font-size: 13px;
      border: 1px solid;
    }
    .alert-warn { background: #fffbeb; border-color: #fde68a; color: #92400e; }
    .alert-info { background: #eff6ff; border-color: #bfdbfe; color: #1e40af; }
  </style>
</head>
<body>
<div class="layout">
  <aside class="sidebar">
    <div class="brand">
      <div class="brand-logo">LT</div>
      <div>
        <div class="brand-title">LajuTiket</div>
        <div class="brand-sub">Corp Travel Admin v3.8</div>
      </div>
    </div>
    <nav class="nav">
      <a href="/dashboard" class="{{ 'active' if active == 'dashboard' else '' }}">Operations Overview</a>
      <a href="/transactions" class="{{ 'active' if active == 'transactions' else '' }}">Ticket Transactions</a>
      <a href="/vendor-return" class="{{ 'active' if active == 'vendor_return' else '' }}">Failed Booking Return</a>
      <a href="/audit-log" class="{{ 'active' if active == 'audit' else '' }}">System Audit Log</a>
      <a href="/export/tiket-transaction.csv">Export Transactions CSV</a>
    </nav>
    <div class="sidebar-footer">
      <div><strong>PT LajuTiket Nusantara</strong></div>
      <div>Internal Ops Intranet</div>
      <div style="margin-top:6px;">Host: lajutiket.com</div>
    </div>
  </aside>
  <main class="main">
    <header class="topbar">
      <h1>{{ title }}</h1>
      <div class="user-pill">
        <span class="user-badge">{{ current_user }} (LT-OPS-042)</span>
        <a href="/login" class="btn btn-outline" style="padding:4px 10px; font-size:12px;">Switch User</a>
      </div>
    </header>
    <div class="content">
      {{ body | safe }}
    </div>
  </main>
</div>
</body>
</html>
"""


def get_current_user():
    return session.get("user_name", "Luqman Hakim")


@app.route("/")
def index():
    return redirect(url_for("dashboard"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if email in ("luqman@lajutiket.com", "luqman") and password == "LajuAdmin2026!":
            session["user_name"] = "Luqman Hakim"
            session["user_email"] = "luqman@lajutiket.com"
            return redirect(url_for("dashboard"))
        elif email in ("audit@lajutiket.com", "admin@lajutiket.com") and password == "Audit2026!":
            session["user_name"] = "Internal Audit"
            session["user_email"] = email
            return redirect(url_for("dashboard"))
        else:
            error = "Invalid corporate credentials."

    login_html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8" />
      <title>Sign In — LajuTiket Admin Portal</title>
      <style>
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: #0b1e36; display:flex; align-items:center; justify-content:center; min-height:100vh; margin:0; }
        .box { background:#fff; padding:34px; border-radius:12px; width:390px; box-shadow: 0 20px 50px rgba(0,0,0,0.35); }
        h2 { margin:0 0 6px; color:#0f172a; }
        p { margin:0 0 20px; color:#64748b; font-size:13px; }
        label { display:block; font-size:12px; font-weight:600; color:#334155; margin-bottom:6px; }
        input { width:100%; padding:10px 12px; border:1px solid #cbd5e1; border-radius:8px; margin-bottom:14px; font-size:14px; box-sizing:border-box; }
        button { width:100%; padding:11px; background:#0f4c81; color:#fff; border:none; border-radius:8px; font-weight:700; cursor:pointer; font-size:14px; }
        button:hover { background:#0a365c; }
        .err { background:#fee2e2; color:#991b1b; padding:9px 12px; border-radius:7px; font-size:13px; margin-bottom:14px; }
        .hint { margin-top:14px; font-size:12px; color:#64748b; background:#f8fafc; padding:10px; border-radius:7px; border:1px solid #e2e8f0; }
      </style>
    </head>
    <body>
      <div class="box">
        <h2>LajuTiket Admin Portal</h2>
        <p>PT LajuTiket Nusantara — Ticketing &amp; Vendor Settlement</p>
        {% if error %}<div class="err">{{ error }}</div>{% endif %}
        <form method="post">
          <label>Corporate Email</label>
          <input type="text" name="email" value="luqman@lajutiket.com" required />
          <label>Password</label>
          <input type="password" name="password" placeholder="Enter password" required />
          <button type="submit">Sign In</button>
        </form>
        <div class="hint">
          Staff Session: <code>luqman@lajutiket.com</code><br/>
          Or <a href="/dashboard">continue directly to active intranet session</a>.
        </div>
      </div>
    </body>
    </html>
    """
    return render_template_string(login_html, error=error)


@app.route("/dashboard")
def dashboard():
    conn = get_db()
    total = conn.execute("SELECT COUNT(*) FROM transactions").fetchone()[0]
    success = conn.execute("SELECT COUNT(*) FROM transactions WHERE payment_status='Success'").fetchone()[0]
    failed = conn.execute("SELECT COUNT(*) FROM transactions WHERE payment_status='Failed'").fetchone()[0]
    returned = conn.execute("SELECT COUNT(*) FROM transactions WHERE payment_status='Failed' AND returned_to_vendor=1").fetchone()[0]
    pending = conn.execute("SELECT COUNT(*) FROM transactions WHERE payment_status='Failed' AND returned_to_vendor=0").fetchone()[0]
    pending_value = conn.execute("SELECT COALESCE(SUM(amount_idr),0) FROM transactions WHERE payment_status='Failed' AND returned_to_vendor=0").fetchone()[0]
    recent_failed = conn.execute(
        "SELECT * FROM transactions WHERE payment_status='Failed' AND returned_to_vendor=0 ORDER BY date DESC"
    ).fetchall()
    conn.close()

    body = render_template_string("""
    <div class="alert alert-warn">
      <strong>Vendor Settlement Notice:</strong> Out of <strong>{{ failed }}</strong> failed transactions in November 2026,
      <strong>{{ returned }}</strong> booking codes have been returned to airline/train/voucher vendors.
      <strong>{{ pending }}</strong> failed booking codes (total value <strong>{{ pending_value | idr }}</strong>) remain <strong>UNRETURNED</strong> in vendor inventory!
    </div>
    <div class="cards">
      <div class="card">
        <div class="card-label">Total Transactions (Nov 2026)</div>
        <div class="card-value">{{ total }}</div>
        <div class="card-sub">Flight, KAI Train &amp; Vouchers</div>
      </div>
      <div class="card">
        <div class="card-label">Payment Success</div>
        <div class="card-value" style="color:#166534;">{{ success }}</div>
        <div class="card-sub">Settled via payment gateway</div>
      </div>
      <div class="card">
        <div class="card-label">Payment Failed</div>
        <div class="card-value" style="color:#991b1b;">{{ failed }}</div>
        <div class="card-sub">Requires PNR release to vendor</div>
      </div>
      <div class="card">
        <div class="card-label">Returned to Vendor</div>
        <div class="card-value" style="color:#0369a1;">{{ returned }} / {{ failed }}</div>
        <div class="card-sub">{{ pending }} failed PNRs still unreturned</div>
      </div>
    </div>

    <div class="panel">
      <div class="panel-header">
        <div>
          <h3 style="font-size:15px;">Unreturned Failed Booking Codes ({{ pending }} Items)</h3>
          <div style="font-size:12px; color:#64748b;">Failed payment transactions whose PNR/voucher codes were NOT reported back to vendor</div>
        </div>
        <div style="display:flex; gap:8px;">
          <a href="/export/tiket-transaction.csv" class="btn btn-outline">Download tiket-transaction.csv</a>
          <a href="/vendor-return?filter=pending" class="btn btn-primary">Open Vendor Return Portal</a>
        </div>
      </div>
      <table>
        <thead>
          <tr>
            <th>Tx ID</th>
            <th>Date</th>
            <th>Booking Code</th>
            <th>Category / Vendor</th>
            <th>Route / Item</th>
            <th>Amount</th>
            <th>Handled By</th>
            <th>Return Status</th>
          </tr>
        </thead>
        <tbody>
          {% for r in recent_failed %}
          <tr>
            <td class="mono">{{ r.tx_id }}</td>
            <td>{{ r.date }}</td>
            <td class="mono" style="color:#991b1b;">{{ r.booking_code }}</td>
            <td>{{ r.category }} &mdash; {{ r.vendor }}</td>
            <td>{{ r.route_or_item }}</td>
            <td>{{ r.amount_idr | idr }}</td>
            <td>{{ r.handled_by }}</td>
            <td><span class="badge badge-warn">Not Returned</span></td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
    """, total=total, success=success, failed=failed, returned=returned, pending=pending, pending_value=pending_value, recent_failed=recent_failed)

    return render_template_string(BASE_HTML, title="Operations Overview", active="dashboard", current_user=get_current_user(), body=body)


@app.route("/transactions")
def transactions():
    status_filter = request.args.get("status", "ALL")
    q = request.args.get("q", "").strip()

    sql = "SELECT * FROM transactions WHERE 1=1"
    params = []
    if status_filter in ("Success", "Failed"):
        sql += " AND payment_status = ?"
        params.append(status_filter)
    if q:
        sql += " AND (booking_code LIKE ? OR passenger_name LIKE ? OR vendor LIKE ? OR tx_id LIKE ?)"
        like_q = f"%{q}%"
        params.extend([like_q, like_q, like_q, like_q])
    sql += " ORDER BY date DESC"

    conn = get_db()
    rows = conn.execute(sql, params).fetchall()
    conn.close()

    body = render_template_string("""
    <div class="panel">
      <div class="panel-header">
        <form method="get" class="filters">
          <input type="text" name="q" value="{{ q }}" placeholder="Search PNR, passenger, vendor..." style="width:240px;" />
          <select name="status">
            <option value="ALL" {{ 'selected' if status_filter == 'ALL' else '' }}>All Statuses (300)</option>
            <option value="Success" {{ 'selected' if status_filter == 'Success' else '' }}>Success (175)</option>
            <option value="Failed" {{ 'selected' if status_filter == 'Failed' else '' }}>Failed (125)</option>
          </select>
          <button type="submit" class="btn btn-primary">Filter</button>
          <a href="/transactions" class="btn btn-outline">Reset</a>
        </form>
        <a href="/export/tiket-transaction.csv" class="btn btn-primary">Export tiket-transaction.csv</a>
      </div>
      <div style="font-size:12px; color:#64748b; margin-bottom:10px;">Showing <strong>{{ rows|length }}</strong> transactions</div>
      <table>
        <thead>
          <tr>
            <th>Tx ID</th>
            <th>Date</th>
            <th>Booking Code</th>
            <th>Category</th>
            <th>Vendor</th>
            <th>Route / Item</th>
            <th>Passenger</th>
            <th>Amount</th>
            <th>Payment Status</th>
            <th>Handled By</th>
          </tr>
        </thead>
        <tbody>
          {% for r in rows %}
          <tr>
            <td class="mono">{{ r.tx_id }}</td>
            <td>{{ r.date }}</td>
            <td class="mono">{{ r.booking_code }}</td>
            <td>{{ r.category }}</td>
            <td>{{ r.vendor }}</td>
            <td>{{ r.route_or_item }}</td>
            <td>{{ r.passenger_name }}</td>
            <td>{{ r.amount_idr | idr }}</td>
            <td>
              {% if r.payment_status == 'Success' %}
                <span class="badge badge-success">Success</span>
              {% else %}
                <span class="badge badge-failed">Failed</span>
              {% endif %}
            </td>
            <td>{{ r.handled_by }}</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
    """, rows=rows, status_filter=status_filter, q=q)

    return render_template_string(BASE_HTML, title="Ticket Transactions", active="transactions", current_user=get_current_user(), body=body)


@app.route("/vendor-return")
def vendor_return():
    filt = request.args.get("filter", "all")
    q = request.args.get("q", "").strip()

    conn = get_db()
    failed_total = conn.execute("SELECT COUNT(*) FROM transactions WHERE payment_status='Failed'").fetchone()[0]
    returned_total = conn.execute("SELECT COUNT(*) FROM transactions WHERE payment_status='Failed' AND returned_to_vendor=1").fetchone()[0]
    pending_total = conn.execute("SELECT COUNT(*) FROM transactions WHERE payment_status='Failed' AND returned_to_vendor=0").fetchone()[0]

    sql = "SELECT * FROM transactions WHERE payment_status='Failed'"
    params = []
    if filt == "returned":
        sql += " AND returned_to_vendor=1"
    elif filt == "pending":
        sql += " AND returned_to_vendor=0"
    if q:
        sql += " AND (booking_code LIKE ? OR vendor LIKE ? OR tx_id LIKE ?)"
        params.extend([f"%{q}%", f"%{q}%", f"%{q}%"])
    sql += " ORDER BY returned_to_vendor ASC, date DESC"
    rows = conn.execute(sql, params).fetchall()
    conn.close()

    body = render_template_string("""
    <div class="cards">
      <div class="card">
        <div class="card-label">Total Failed Transactions</div>
        <div class="card-value">{{ failed_total }}</div>
        <div class="card-sub">Failed payments with issued PNRs</div>
      </div>
      <div class="card">
        <div class="card-label">Returned to Vendor</div>
        <div class="card-value" style="color:#166534;">{{ returned_total }}</div>
        <div class="card-sub">Properly released to airline/KAI</div>
      </div>
      <div class="card">
        <div class="card-label">Missing / Not Returned</div>
        <div class="card-value" style="color:#991b1b;">{{ pending_total }}</div>
        <div class="card-sub">Discrepancy flagged by reconciliation</div>
      </div>
    </div>

    <div class="panel">
      <div class="panel-header">
        <form method="get" class="filters">
          <input type="text" name="q" value="{{ q }}" placeholder="Search Booking Code / Vendor..." />
          <select name="filter">
            <option value="all" {{ 'selected' if filt == 'all' else '' }}>All Failed ({{ failed_total }})</option>
            <option value="pending" {{ 'selected' if filt == 'pending' else '' }}>Not Returned ({{ pending_total }})</option>
            <option value="returned" {{ 'selected' if filt == 'returned' else '' }}>Returned to Vendor ({{ returned_total }})</option>
          </select>
          <button type="submit" class="btn btn-primary">Apply</button>
        </form>
        <div style="font-size:12px; color:#64748b;">Vendor PNR Release Reporting Queue</div>
      </div>

      <table>
        <thead>
          <tr>
            <th>Tx ID</th>
            <th>Booking Code</th>
            <th>Vendor</th>
            <th>Route / Item</th>
            <th>Failure Reason</th>
            <th>Amount</th>
            <th>Status</th>
            <th>Vendor Return Ref</th>
            <th>Return Timestamp</th>
          </tr>
        </thead>
        <tbody>
          {% for r in rows %}
          <tr>
            <td class="mono">{{ r.tx_id }}</td>
            <td class="mono">{{ r.booking_code }}</td>
            <td>{{ r.vendor }}</td>
            <td>{{ r.route_or_item }}</td>
            <td>{{ r.failure_reason }}</td>
            <td>{{ r.amount_idr | idr }}</td>
            <td>
              {% if r.returned_to_vendor == 1 %}
                <span class="badge badge-success">Returned</span>
              {% else %}
                <span class="badge badge-warn">Not Returned</span>
              {% endif %}
            </td>
            <td class="mono">{{ r.return_ref or '-' }}</td>
            <td>{{ r.return_date or 'Pending' }}</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
    """, failed_total=failed_total, returned_total=returned_total, pending_total=pending_total, rows=rows, filt=filt, q=q)

    return render_template_string(BASE_HTML, title="Failed Booking Return Portal", active="vendor_return", current_user=get_current_user(), body=body)


@app.route("/audit-log")
def audit_log():
    conn = get_db()
    logs = conn.execute("SELECT * FROM audit_logs ORDER BY timestamp DESC").fetchall()
    conn.close()

    body = render_template_string("""
    <div class="panel">
      <div class="panel-header">
        <h3 style="font-size:15px;">Portal Access &amp; Export Audit Trail</h3>
      </div>
      <table>
        <thead>
          <tr>
            <th>Timestamp</th>
            <th>Actor</th>
            <th>Action</th>
            <th>Details</th>
            <th>Source IP</th>
          </tr>
        </thead>
        <tbody>
          {% for l in logs %}
          <tr>
            <td class="mono">{{ l.timestamp }}</td>
            <td>{{ l.actor }}</td>
            <td><span class="badge badge-warn">{{ l.action }}</span></td>
            <td>{{ l.details }}</td>
            <td class="mono">{{ l.ip_address }}</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
    """, logs=logs)

    return render_template_string(BASE_HTML, title="System Audit Log", active="audit", current_user=get_current_user(), body=body)


@app.route("/export/tiket-transaction.csv")
def export_csv():
    conn = get_db()
    rows = conn.execute("SELECT * FROM transactions ORDER BY date ASC").fetchall()
    conn.execute(
        "INSERT INTO audit_logs (timestamp, actor, action, details, ip_address) VALUES (?, ?, ?, ?, ?)",
        (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            session.get("user_email", "luqman@lajutiket.com"),
            "EXPORT_CSV",
            "Exported tiket-transaction.csv (300 rows)",
            request.remote_addr or "127.0.0.1",
        ),
    )
    conn.commit()
    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "transaction_id", "transaction_date", "booking_code", "category",
        "vendor", "route_or_item", "passenger_name", "amount_idr",
        "payment_status", "failure_reason", "handled_by"
    ])
    for r in rows:
        writer.writerow([
            r["tx_id"], r["date"], r["booking_code"], r["category"],
            r["vendor"], r["route_or_item"], r["passenger_name"],
            r["amount_idr"], r["payment_status"], r["failure_reason"],
            r["handled_by"],
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=tiket-transaction.csv"},
    )


if __name__ == "__main__":
    if not os.path.exists(DB_PATH):
        import data_seed
        data_seed.seed_database()
    port = int(os.environ.get("LAJUTIKET_PORT", "80"))
    print(f"Starting LajuTiket Admin Portal on http://0.0.0.0:{port}")
    app.run(host="0.0.0.0", port=port, debug=False)

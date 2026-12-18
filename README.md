# Smart Payment Tracker

A lightweight Python & Streamlit web dashboard to track paid vs. pending invoices, calculate aging buckets, split records by department, and generate one-click payment follow-up reminders.

Built to simplify repetitive Accounts Receivable (A/R) and spreadsheet tracking workflows without heavy accounting software.

---

## Key Features

- **Instant Demo Mode:** Loads a built-in dummy dataset automatically so anyone can explore the dashboard right away.
- **CSV / Excel Upload:** Drop in your own `.csv` or `.xlsx` invoice sheet to analyze it instantly.
- **KPI Overview:** Live metrics for *Total Billed*, *Total Collected*, *Overdue Amount*, and *Collection Rate (%)*.
- **Automatic Aging Buckets:** Classifies unpaid invoices into `Current`, `1-30 Days`, `31-60 Days`, and `60+ Days` overdue with an interactive Plotly bar chart.
- **Department-Wise Filtering:** Quickly isolate and review invoices by department.
- **One-Click Follow-Up Generator:** Drafts polite (1–30 days) or firm (30+ days) payment reminder messages with a direct **Open in WhatsApp** link.

---

## Sample excel
[sample_invoices.xlsx](https://github.com/user-attachments/files/36547464/sample_invoices.xlsx)


## Screenshots


<img width="1365" height="633" alt="Screenshot 2026-12-17 211208" src="https://github.com/user-attachments/assets/04a17afc-00cf-469e-a1d6-c9da9d1e6c80" />
<img width="1365" height="629" alt="Screenshot 2026-12-17 211226" src="https://github.com/user-attachments/assets/cd2ac1d6-3727-415f-a362-14e989e598a8" />

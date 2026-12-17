import streamlit as st
import pandas as pd
import plotly.express as px
from urllib.parse import quote
from datetime import date

st.set_page_config(page_title="Smart Payment Tracker", layout="wide")
st.title("Smart Payment Tracker")
st.caption("Upload an invoice sheet (CSV/Excel) or explore with built-in sample data.")

def load_sample_data():
    return pd.DataFrame([
        {"Invoice_ID": "INV-1001", "Client": "Apex Traders", "Department": "Sales", "Amount": 45000, "Due_Date": "2026-10-15", "Status": "Pending"},
        {"Invoice_ID": "INV-1002", "Client": "Kiran Logistics", "Department": "Operations", "Amount": 18500, "Due_Date": "2026-11-28", "Status": "Pending"},
        {"Invoice_ID": "INV-1003", "Client": "Bright Media", "Department": "Marketing", "Amount": 32000, "Due_Date": "2026-12-25", "Status": "Pending"},
        {"Invoice_ID": "INV-1004", "Client": "GreenTech Foods", "Department": "Sales", "Amount": 60000, "Due_Date": "2026-11-10", "Status": "Paid"},
        {"Invoice_ID": "INV-1005", "Client": "Metro Supplies", "Department": "Operations", "Amount": 27000, "Due_Date": "2026-09-20", "Status": "Pending"},
    ])

uploaded = st.sidebar.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])
if uploaded:
    df = pd.read_csv(uploaded) if uploaded.name.endswith(".csv") else pd.read_excel(uploaded)
else:
    st.sidebar.info("Using sample dataset. Upload your own file to override.")
    df = load_sample_data()

# Process dates and aging
df["Due_Date"] = pd.to_datetime(df["Due_Date"]).dt.date
today = date.today()
df["Days_Overdue"] = df.apply(
    lambda r: max((today - r["Due_Date"]).days, 0) if str(r["Status"]).lower() != "paid" else 0, axis=1
)

def get_bucket(row):
    if str(row["Status"]).lower() == "paid":
        return "Paid"
    d = row["Days_Overdue"]
    if d == 0:
        return "Current"
    elif d <= 30:
        return "1-30 Days"
    elif d <= 60:
        return "31-60 Days"
    return "60+ Days"

df["Aging_Bucket"] = df.apply(get_bucket, axis=1)

# KPIs
total_billed = df["Amount"].sum()
total_paid = df.loc[df["Status"].str.lower() == "paid", "Amount"].sum()
total_overdue = df.loc[df["Days_Overdue"] > 0, "Amount"].sum()
collection_rate = (total_paid / total_billed * 100) if total_billed else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Billed", f"₹{total_billed:,.0f}")
c2.metric("Total Collected", f"₹{total_paid:,.0f}")
c3.metric("Overdue Amount", f"₹{total_overdue:,.0f}")
c4.metric("Collection Rate", f"{collection_rate:.1f}%")

tab1, tab2, tab3 = st.tabs(["Overview", "Department View", "Follow-Up Generator"])

with tab1:
    aging_summary = df.groupby("Aging_Bucket", as_index=False)["Amount"].sum()
    fig = px.bar(aging_summary, x="Aging_Bucket", y="Amount", title="Invoice Aging Breakdown", color="Aging_Bucket")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df, use_container_width=True)

with tab2:
    dept = st.selectbox("Select Department", sorted(df["Department"].unique()))
    dept_df = df[df["Department"] == dept]
    st.dataframe(dept_df, use_container_width=True)

with tab3:
    overdue_df = df[df["Days_Overdue"] > 0]
    if overdue_df.empty:
        st.success("No overdue invoices!")
    else:
        for _, row in overdue_df.iterrows():
            tone = "Firm" if row["Days_Overdue"] > 30 else "Polite"
            if tone == "Polite":
                msg = f"Hi {row['Client']}, quick reminder that {row['Invoice_ID']} for ₹{row['Amount']:,.0f} was due on {row['Due_Date']}. Please let us know if you need any details."
            else:
                msg = f"Hi {row['Client']}, {row['Invoice_ID']} for ₹{row['Amount']:,.0f} is now {row['Days_Overdue']} days overdue. Could you please share an updated payment date?"
            wa_link = f"https://wa.me/?text={quote(msg)}"
            with st.expander(f"{row['Invoice_ID']} — {row['Client']} (₹{row['Amount']:,.0f} | {row['Days_Overdue']} days overdue)"):
                st.code(msg, language=None)
                st.markdown(f"[Open in WhatsApp]({wa_link})")
from datetime import date

import streamlit as st

import db
from money import summary

CATEGORIES = ["Food", "Travel", "Rent", "Bills", "Study", "Shopping", "Fun", "Other"]

st.set_page_config(page_title="Money Flow")
st.title("Money Flow")

# 1. Money I have
income = st.number_input("Money I have (₹)", min_value=0.0, step=100.0, value=db.get_income())
if income != db.get_income():
    db.set_income(income)

# 2. Add a spend
with st.form("add", clear_on_submit=True):
    amount = st.number_input("Amount (₹)", min_value=0.0, step=10.0)
    category = st.selectbox("Category", CATEGORIES)
    note = st.text_input("Note (optional)")
    day = st.date_input("Date", date.today())
    if st.form_submit_button("Add spend"):
        if amount > 0:
            db.add_spend(amount, category, note, day)
        else:
            st.warning("Enter an amount first.")

# 3. Totals and where most of it goes
spends = db.all_spends()
spent, left, top = summary(income, spends)
a, b = st.columns(2)
a.metric("Spent", f"₹{spent:,.0f}")
b.metric("Left", f"₹{left:,.0f}")

if top:
    st.subheader(f"Most of it goes to {top[0][0]}")
    for name, total in top:
        st.progress(total / spent, text=f"{name}: ₹{total:,.0f} ({total / spent:.0%})")

# 4. Edit or delete
st.subheader("My spends")
if not spends:
    st.write("No spends yet. Add your first one.")
for s in spends:
    with st.expander(f"₹{s['amount']:,.0f} · {s['category']} · {s['date']}"):
        with st.form(f"edit{s['id']}"):
            new_amount = st.number_input("Amount (₹)", min_value=1.0, value=max(1.0, s["amount"]))
            new_cat = st.selectbox("Category", CATEGORIES, index=CATEGORIES.index(s["category"]))
            new_note = st.text_input("Note", s["note"])
            new_day = st.date_input("Date", date.fromisoformat(s["date"]))
            if st.form_submit_button("Update"):
                db.update_spend(s["id"], new_amount, new_cat, new_note, new_day)
                st.rerun()
            if st.form_submit_button("Delete"):
                db.delete_spend(s["id"])
                st.rerun()

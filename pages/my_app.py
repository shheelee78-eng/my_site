import pandas as pd
import streamlit as st

st.title("💸 용돈 기록장")
if "expenses" not in st.session_state:
    st.session_state.expenses = []

budget = st.number_input("이번 달 예산(원)", 0, 5_000_000, 300_000, step=10_000)
with st.form("add", clear_on_submit=True):
    kind = st.selectbox("분류", ["식비", "교통", "카페", "취미", "기타"])
    price = st.number_input("금액(원)", 0, 5_000_000, 0, step=500)
    if st.form_submit_button("기록") and price > 0:
        st.session_state.expenses.append({"분류": kind, "금액": price})

if st.session_state.expenses:
    table = pd.DataFrame(st.session_state.expenses)
    total = int(table["금액"].sum())
    st.metric("남은 돈", f"{budget - total:,}원")
    if total > budget:
        st.error("예산을 넘었습니다!")
    st.bar_chart(table.groupby("분류")["금액"].sum())
    st.dataframe(table)
    st.download_button("CSV로 저장", table.to_csv(index=False).encode("utf-8-sig"), "money.csv")

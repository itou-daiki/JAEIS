import streamlit as st

st.title("JAEIS2026")

a = st.number_input("数字を入力", value=1, key="a")
b = st.number_input("数字を入力", value=1, key="b")

if st.button("かけざん"):
    st.subheader(a * b)
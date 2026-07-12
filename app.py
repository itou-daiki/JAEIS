import streamlit as st

st.title("JAEIS2026")

a = st.number_input("数字を入力",1)
b = st.number_input("数字を入力",1)


if st.button("かけざん"):
    st.write("a*b")

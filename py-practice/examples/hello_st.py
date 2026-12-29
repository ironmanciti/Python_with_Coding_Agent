# Section 10 수업 1: 첫 화면
# 실행: streamlit run examples/hello_st.py
import streamlit as st

st.title("인사하기")
name = st.text_input("이름")

if st.button("확인"):
    st.write(f"안녕하세요, {name}님")

# Section 10 수업 3: 입력 위젯
# 실행: streamlit run examples/input_st.py
import streamlit as st

name = st.text_input("이름")
score = st.number_input("점수", min_value=0,
                        max_value=100, value=0)
level = st.radio("과정", ["입문", "중급"])
show = st.checkbox("결과 표시")

if show:
    st.write(f"{name}님, {level} 과정 {score}점")

# Section 10 수업 4: 재실행과 변수
# 실행: streamlit run examples/count_bad.py
# 증가 버튼을 여러 번 눌러도 횟수가 1에서 늘어나지 않는 것을 확인합니다.
import streamlit as st

count = 0
if st.button("증가"):
    count += 1
st.write(f"횟수: {count}")

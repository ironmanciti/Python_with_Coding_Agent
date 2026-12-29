# Section 10 수업 4: st.session_state
# 실행: streamlit run examples/count_ok.py
# 증가 버튼을 누를 때마다 횟수가 1, 2, 3으로 늘어나는 것을 확인합니다.
import streamlit as st

if "count" not in st.session_state:
    st.session_state["count"] = 0

if st.button("증가"):
    st.session_state["count"] += 1

st.write(f"횟수: {st.session_state['count']}")

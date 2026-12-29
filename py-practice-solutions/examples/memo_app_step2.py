# Section 10 실습 2: 메모 목록 (AI가 작성한 예)
# 실습 3에서 이 파일을 memo_app.py 로 수정합니다.
# 실행: streamlit run examples/memo_app.py
import streamlit as st

st.title("메모 목록")
if "memos" not in st.session_state:
    st.session_state["memos"] = []

memo = st.text_input("메모")
if st.button("추가"):
    st.session_state["memos"].append(memo)

for i, text in enumerate(st.session_state["memos"]):
    st.write(f"{i + 1}. {text}")

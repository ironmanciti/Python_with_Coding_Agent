# Section 10 실습 3: 메모 목록 완성 (AI가 작성한 예)
# 실행: streamlit run examples/memo_app.py
import streamlit as st

st.title("메모 목록")
if "memos" not in st.session_state:
    st.session_state["memos"] = []

# 입력란과 추가 버튼을 폼으로 묶고, 제출한 뒤 입력란을 비운다
with st.form("memo-form", clear_on_submit=True):
    memo = st.text_input("메모")
    submitted = st.form_submit_button("추가")

if submitted:
    st.session_state["memos"].append(memo)

# 메모마다 삭제 버튼을 둔다
for i, text in enumerate(st.session_state["memos"]):
    col_text, col_delete = st.columns([5, 1])
    col_text.write(f"{i + 1}. {text}")
    if col_delete.button("삭제", key=f"delete-{i}"):
        st.session_state["memos"].pop(i)
        st.rerun()

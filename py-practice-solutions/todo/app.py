# 할 일 목록 화면 (Streamlit)
# 실행: streamlit run todo/app.py
import streamlit as st

import service
import store

st.title("할 일 목록")

# 입력 폼: 제출하면 제목을 검증한 뒤 저장소에 추가한다
with st.form("todo-form", clear_on_submit=True):
    title = st.text_input("할 일", placeholder="할 일을 입력하세요")
    submitted = st.form_submit_button("추가")

if submitted:
    try:
        store.add_todo(service.clean_title(title))
    except service.TodoError as e:
        st.error(str(e))

todos = store.get_todos()
status = st.radio("보기", ["전체", "진행 중", "완료"], horizontal=True)

# 항목마다 완료 체크박스와 삭제 버튼을 둔다
for todo in service.filter_todos(todos, status):
    col_title, col_delete = st.columns([5, 1])
    done = col_title.checkbox(
        todo.title, value=todo.completed,
        key=f"done-{todo.id}")
    if done != todo.completed:
        store.update_todo(todo.id, completed=done)
        st.rerun()
    if col_delete.button("삭제",
                         key=f"delete-{todo.id}"):
        store.delete_todo(todo.id)
        st.rerun()

st.caption(f"남은 할 일 {service.count_left(todos)}개")

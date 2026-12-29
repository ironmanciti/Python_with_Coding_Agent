# Section 10 실습 1: 학점 계산기 (AI가 작성한 예)
# 실행: streamlit run examples/grade_app.py
import streamlit as st


def get_grade(score: int) -> str:
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    return "F"


st.title("학점 계산기")
score = st.number_input("점수", min_value=0,
                        max_value=100, value=0)

if st.button("계산"):
    grade = get_grade(score)
    st.write(f"{score}점은 {grade}입니다")

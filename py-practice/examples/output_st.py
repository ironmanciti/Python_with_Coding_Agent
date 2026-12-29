# Section 10 수업 2: 화면에 표시하기
# 실행: streamlit run examples/output_st.py
import streamlit as st

# 글자 표시
st.title("주문 내역")
st.header("오늘의 주문")
st.write("총 2건입니다")
st.caption("가격 단위: 원")

# 표와 메시지
orders = [
    {"상품": "키보드", "수량": 1, "가격": 45000},
    {"상품": "마우스", "수량": 2, "가격": 18000},
]
st.table(orders)

st.success("주문이 완료되었습니다")
st.error("재고가 부족합니다")
st.info("배송은 2일 걸립니다")

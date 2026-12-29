# 실전 응용 문제: 영수증 계산기 (Section 2)
# 실행: python playground/receipt.py

# 1. 입력: input()의 결과는 문자열이므로 단가와 수량은 int()로 변환합니다
name = input("상품명: ")
price = int(input("단가: "))
count = int(input("수량: "))

# 2. 계산
total = price * count
tax = total * 10 // 100       # 합계의 10%. // 로 나누어 정수로 계산합니다
payment = total
payment += tax                # 결제 금액 = 합계 + 부가세

# 3. 출력: {값:,} 는 천 단위 쉼표를 붙입니다
print("----- 영수증 -----")
print(f"상품명: {name}")
print(f"단가: {price:,}원")
print(f"수량: {count}개")
print(f"합계: {total:,}원")
print(f"부가세: {tax:,}원")
print(f"결제 금액: {payment:,}원")

""" 실행 예
상품명: 노트
단가: 1500
수량: 10
----- 영수증 -----
상품명: 노트
단가: 1,500원
수량: 10개
합계: 15,000원
부가세: 1,500원
결제 금액: 16,500원
"""

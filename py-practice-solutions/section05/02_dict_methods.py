# 실습 5-2. 메서드와 None 처리 (수업 2 ~ 3)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 5-2 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 없는 키에 기본값을 돌려주는 메서드
# 빈칸 2: (키, 값) 쌍을 꺼내는 메서드
# 빈칸 3: 값만 꺼내는 메서드
# 빈칸 4: 왼쪽이 Falsy이면 오른쪽 값을 쓰는 연산자

prices = {"apple": 1000, "banana": 500}

print(prices.get("cherry", 0))        # 빈칸 1

for name, price in prices.items():      # 빈칸 2
    print(f"{name}: {price}원")

total = 0
for price in prices.values():            # 빈칸 3
    total += price
print(total)

nickname = None
print(nickname or "손님")             # 빈칸 4

""" 기대 출력
0  <- 빈칸 1
apple: 1000원  <- 빈칸 2
banana: 500원  <- 빈칸 2
1500  <- 빈칸 3
손님  <- 빈칸 4
"""

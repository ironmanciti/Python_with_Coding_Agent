# 실습 5-2. 딕셔너리 메서드, 순회, None 처리 (수업 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 5-2 를 입력합니다.

prices = {"apple": 1000, "banana": 500}

# 1. 메서드: get 은 키가 없어도 KeyError 없이 None 이나 기본값을 돌려줍니다
print(prices.get("apple"))    # 빈칸 1: 키로 값을 안전하게 조회하는 메서드
print(prices.get("cherry"))   # 키가 없으므로 None 입니다
print(prices.get("cherry", 0))  # 빈칸 2: 키가 없을 때 돌려줄 기본값 (숫자)

# list() 는 꺼낸 것을 한 줄로 보기 위해 사용합니다
print(list(prices.keys()))    # 빈칸 3: 모든 키를 꺼내는 메서드
print(list(prices.values()))  # 빈칸 4: 모든 값을 꺼내는 메서드
print(list(prices.items()))   # 빈칸 5: (키, 값) 쌍을 모두 꺼내는 메서드

# 2. 순회: 키를 추가한 순서대로 꺼냅니다
for name in prices:           # 빈칸 6: 그대로 순회하면 키가 나오는 딕셔너리
    print(name)

for name, price in prices.items():  # 빈칸 7: 변수 두 개로 받을 (키, 값) 쌍을 꺼내는 메서드
    print(f"{name}: {price}원")

total = 0
for price in prices.values():  # 빈칸 8: 합계를 구할 값만 꺼내는 메서드
    total += price            # 빈칸 9: 기존 값에 더해서 다시 저장하는 연산자
print(total)

# 3. None 처리: get 의 기본값은 키가 없을 때만, or 는 None, "", 0 일 때 모두 쓰입니다
user = {"nickname": None, "point": 0}

print(user.get("email", "없음"))  # 빈칸 10: 키가 없을 때 돌려줄 기본값 (문자열)
print(user.get("nickname", "없음"))  # 키가 있으므로 저장된 값 None 이 나옵니다
print(user["nickname"] or "손님")  # 빈칸 11: 왼쪽이 Falsy이면 오른쪽 값을 쓰는 연산자
print(user["point"] or 100)   # 0도 Falsy이므로 100으로 바뀝니다

if user["point"] is not None:  # 빈칸 12: None이 아닌지 확인하는 연산자 (두 단어)
    print(user["point"])      # 0은 None이 아니므로 그대로 출력됩니다

""" 기대 출력
1000  <- 빈칸 1
None
0  <- 빈칸 2
['apple', 'banana']  <- 빈칸 3
[1000, 500]  <- 빈칸 4
[('apple', 1000), ('banana', 500)]  <- 빈칸 5
apple  <- 빈칸 6
banana  <- 빈칸 6
apple: 1000원  <- 빈칸 7
banana: 500원  <- 빈칸 7
1500  <- 빈칸 8, 9
없음  <- 빈칸 10
None
손님  <- 빈칸 11
100
0  <- 빈칸 12
"""

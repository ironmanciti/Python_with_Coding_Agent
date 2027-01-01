# 실습 4-2. 인자 전달 (수업 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 4-2 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 매개변수에 기본값을 지정하는 기호
# 빈칸 2: 수량을 받는 매개변수 이름
# 빈칸 3: 5000에서 얼마를 빼야 4500이 되는지

def make_greeting(name: str, greeting: str = "안녕하세요") -> str:  # 빈칸 1
    return f"{greeting}, {name}님"


def calc_price(price: int, quantity: int = 1,
               discount: int = 0) -> int:
    return price * quantity - discount


print(make_greeting("Kim"))
print(make_greeting("Lee", "반갑습니다"))
print(calc_price(5000, quantity=2))          # 빈칸 2
print(calc_price(5000, discount=500))   # 빈칸 3

""" 기대 출력
안녕하세요, Kim님  <- 빈칸 1
반갑습니다, Lee님  <- 빈칸 1
10000  <- 빈칸 2
4500  <- 빈칸 3
"""

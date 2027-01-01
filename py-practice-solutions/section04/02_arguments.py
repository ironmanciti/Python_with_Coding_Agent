# 실습 4-2. 기본값 인자와 키워드 인자 (수업 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 4-2 를 입력합니다.


# 1. 기본값 인자: 인자를 생략하면 기본값을 사용합니다
def greet(name: str, greeting: str = "안녕하세요") -> str:  # 빈칸 1: 매개변수에 기본값을 지정하는 기호
    return f"{greeting}, {name}님"


print(greet("Kim"))           # greeting 을 생략했으므로 기본값을 사용합니다
print(greet("Lee", "반갑습니다"))  # 빈칸 2: 기본값 대신 사용할 인사말 (문자열)


# 2. 기본값의 위치: 기본값이 있는 매개변수는 뒤쪽에 둡니다
# def order(count: int = 1, menu: str) 처럼 앞에 두면 SyntaxError 가 발생합니다
def order(menu: str, count: int = 1) -> str:  # 빈칸 3: 개수를 생략했을 때 사용할 기본값 (숫자)
    return f"{menu} {count}개"


print(order("커피"))
print(order("주스", 3))         # 빈칸 4: 생략할 수 없는 첫 번째 인자 (문자열)


# 3. 위치 인자: 적은 순서대로 매개변수에 전달합니다
def calc_price(price: int, quantity: int = 1,
               discount: int = 0) -> int:  # 빈칸 5: 할인이 없을 때의 기본값 (숫자)
    return price * quantity - discount


print(calc_price(5000))
print(calc_price(5000, 3))    # 빈칸 6: 두 번째 매개변수 quantity 에 전달할 수량

# 4. 키워드 인자: 이름=값 형식으로 원하는 인자만 전달하며, 순서와 관계없습니다
print(calc_price(5000, discount=1000))  # 빈칸 7: 할인 금액을 받는 매개변수 이름
print(calc_price(5000, discount=500))  # 빈칸 8: 결과가 4500이 되는 할인 금액
print(calc_price(quantity=2, price=5000))  # 빈칸 9: 수량을 받는 매개변수 이름
print(calc_price(discount=1000, quantity=3, price=5000))  # 빈칸 10: 가격을 받는 매개변수 이름

# 5. 함께 쓰기: 위치 인자를 먼저 적고, 키워드 인자를 뒤에 적습니다
# calc_price(quantity=2, 5000) 처럼 순서를 바꾸면 SyntaxError 가 발생합니다
print(calc_price(5000, quantity=2, discount=1000))  # 빈칸 11: 이름 없이 먼저 적는 가격 (결과는 9000)

""" 기대 출력
안녕하세요, Kim님  <- 빈칸 1
반갑습니다, Lee님  <- 빈칸 2
커피 1개  <- 빈칸 3
주스 3개  <- 빈칸 4
5000  <- 빈칸 5
15000  <- 빈칸 6
4000  <- 빈칸 7
4500  <- 빈칸 8
10000  <- 빈칸 9
14000  <- 빈칸 10
9000  <- 빈칸 11
"""

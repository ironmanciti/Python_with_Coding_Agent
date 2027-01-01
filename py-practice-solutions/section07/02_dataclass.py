# 실습 7-2. 특수 메서드와 dataclass (수업 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 7-2 를 입력합니다.

from dataclasses import dataclass


# 1. 특수 메서드: 이름 앞뒤에 밑줄이 두 개씩 있으며, 정해진 상황에서 Python 이 호출합니다
class Point:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:  # 빈칸 1: 리스트 안에서 출력할 때 호출되는 메서드
        return f"Point(x={self.x}, y={self.y})"

    def __str__(self) -> str:  # 빈칸 2: print() 나 f-string 으로 출력할 때 호출되는 메서드
        return f"({self.x}, {self.y})"


p = Point(1, 2)
print(p)
print(f"좌표: {p}")
print([p])
print(repr(p))                # 빈칸 3: __repr__ 의 결과를 돌려주는 함수


# 2. 이름 규칙: 밑줄(_)로 시작하는 이름은 클래스 밖에서 사용하지 않기로 한 약속입니다
class Account:
    def __init__(self, owner: str, balance: int) -> None:
        self.owner = owner
        self._balance = balance  # 빈칸 4: 밑줄 하나로 시작하는 내부용 잔액 속성의 이름

    def deposit(self, amount: int) -> None:
        if amount <= 0:       # 빈칸 5: 0 이하인지 비교하는 연산자
            return            # 잘못된 금액이면 입금하지 않고 끝냅니다
        self._balance += amount

    def get_balance(self) -> int:
        return self._balance  # 빈칸 6: 돌려줄 내부용 잔액 속성


acc = Account("Kim", 1000)
acc.deposit(500)
acc.deposit(-300)
print(acc.owner, acc.get_balance())  # 잔액은 메서드로 확인합니다


# 3. 일반 클래스의 동작: 속성 값이 같아도 == 의 결과는 False 입니다
class PlainPoint:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


print(PlainPoint(1, 2) == PlainPoint(1, 2))


# 4. 데코레이터와 dataclass: @이름 은 바로 아래의 함수나 클래스에 기능을 더합니다
# @dataclass 는 __init__, __repr__, __eq__ 를 자동으로 만듭니다
@dataclass                    # 빈칸 7: 맨 위에서 import 한 데코레이터의 이름
class Point:                  # 1번의 Point 를 dataclass 로 다시 정의합니다
    x: int                    # 빈칸 8: 정수 속성 x (아래 줄과 같은 형식)
    y: int


p = Point(1, 2)
print(p)
print(p == Point(1, 2))       # 빈칸 9: 속성 값이 같은지 비교하는 연산자


# 5. 기본값과 읽기 전용: 기본값이 있는 속성은 뒤에 둡니다
@dataclass(frozen=True)       # 빈칸 10: 값을 바꿀 수 없게 만드는 인자 이름
class Product:
    name: str
    price: int = 0            # 빈칸 11: 가격을 생략했을 때의 기본값 (숫자)

    def with_tax(self) -> int:
        return int(self.price * 1.1)  # 빈칸 12: 인스턴스에 저장된 가격 속성


book = Product("Book", 12000)
print(book)
print(book.with_tax())
print(Product("Sample"))
# 읽기 전용이므로 book.price = 9000 을 실행하면 FrozenInstanceError 가 발생합니다

""" 기대 출력
(1, 2)  <- 빈칸 2
좌표: (1, 2)  <- 빈칸 2
[Point(x=1, y=2)]  <- 빈칸 1, 2
Point(x=1, y=2)  <- 빈칸 1, 3
Kim 1500  <- 빈칸 4, 5, 6
False
Point(x=1, y=2)  <- 빈칸 7, 8
True  <- 빈칸 7, 9
Product(name='Book', price=12000)  <- 빈칸 10
13200  <- 빈칸 12
Product(name='Sample', price=0)  <- 빈칸 11
"""

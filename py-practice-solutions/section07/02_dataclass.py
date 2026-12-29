# 실습 7-2. dataclass (수업 4)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 7-2 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 클래스 위에 붙이는 데코레이터 이름
# 빈칸 2: 기대 출력의 첫 줄에서 quantity의 값
# 빈칸 3: 속성 값이 같은지 비교하는 연산자

from dataclasses import dataclass            # 빈칸 1


@dataclass
class Product:
    name: str
    price: int
    quantity: int = 1                 # 빈칸 2

    def total(self) -> int:
        return self.price * self.quantity


p1 = Product("Pen", 1500)
p2 = Product("Pen", 1500)
p3 = Product("Note", 3000, quantity=2)
print(p1)
print(p1 == p2)                       # 빈칸 3
print(p3.total())

""" 기대 출력
Product(name='Pen', price=1500, quantity=1)  <- 빈칸 1, 2
True  <- 빈칸 3
6000  <- 빈칸 1
"""

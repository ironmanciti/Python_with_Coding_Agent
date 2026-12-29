# 실습 7-1. 클래스와 상속 (수업 1 ~ 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 7-1 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 인스턴스를 만들 때 자동으로 호출되는 메서드
# 빈칸 2: 메서드를 호출한 인스턴스 자신
# 빈칸 3: 물려받을 부모 클래스
# 빈칸 4: 부모 클래스의 메서드를 호출하는 함수

class Account:
    def __init__(self, owner: str, balance: int = 0) -> None:  # 빈칸 1
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: int) -> None:
        self.balance += amount                  # 빈칸 2


class SavingAccount(Account):                      # 빈칸 3
    def __init__(self, owner: str, rate: float) -> None:
        super().__init__(owner)                  # 빈칸 4
        self.rate = rate


acc = Account("Kim", 1000)
acc.deposit(500)
print(acc.owner, acc.balance)

saving = SavingAccount("Lee", 0.03)
saving.deposit(2000)
print(saving.owner, saving.balance, saving.rate)

""" 기대 출력
Kim 1500  <- 빈칸 1, 2
Lee 2000 0.03  <- 빈칸 3, 4
"""

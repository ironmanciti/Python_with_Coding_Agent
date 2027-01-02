# 가계부의 거래 클래스: 거래(Transaction), 수입(Income), 지출(Expense)
from dataclasses import dataclass


@dataclass
class Transaction:
    """거래 한 건"""
    date: str
    category: str
    amount: int
    memo: str = ""

    def kind(self) -> str:
        """거래의 종류를 반환한다. 자식 클래스에서 다시 정의한다."""
        return "거래"

    def signed_amount(self) -> int:
        """잔액을 계산할 때 더할 금액을 반환한다."""
        return self.amount

    def __str__(self) -> str:
        return (f"{self.date} [{self.kind()}] {self.category}"
                f" {self.amount:,}원 {self.memo}").strip()


class Income(Transaction):
    """수입"""

    def kind(self) -> str:
        return "수입"


class Expense(Transaction):
    """지출"""

    def kind(self) -> str:
        return "지출"

    def signed_amount(self) -> int:
        return -self.amount

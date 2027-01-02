# 가계부의 로직: 입력 검증, 월별 선택, 집계
from models import Expense, Income, Transaction


class LedgerError(Exception):
    """입력이 규칙에 맞지 않을 때 발생시키는 예외"""
    pass


def parse_amount(text: str) -> int:
    """입력한 금액을 정수로 변환한다. 쉼표와 공백은 제거한다."""
    try:
        amount = int(text.replace(",", "").strip())
    except ValueError:
        raise LedgerError("금액은 숫자로 입력하세요")
    if amount <= 0:
        raise LedgerError("금액은 0보다 커야 합니다")
    return amount


def clean_date(text: str) -> str:
    """날짜가 2027-01-15 형식인지 확인하고, 공백을 제거하여 반환한다."""
    date = text.replace(" ", "")
    parts = date.split("-")
    if [len(part) for part in parts] != [4, 2, 2]:
        raise LedgerError("날짜는 2027-01-15 형식으로 입력하세요")
    try:
        year, month, day = [int(part) for part in parts]
    except ValueError:
        raise LedgerError("날짜는 2027-01-15 형식으로 입력하세요")
    if month < 1 or month > 12 or day < 1 or day > 31:
        raise LedgerError("월은 1 ~ 12, 일은 1 ~ 31 로 입력하세요")
    return date


def make_transaction(kind: str, date: str, category: str,
                     amount: str, memo: str = "") -> Transaction:
    """입력한 문자열을 검증하여 수입 또는 지출 객체를 만든다."""
    if kind not in ["수입", "지출"]:
        raise LedgerError("종류는 1 또는 2 로 입력하세요")
    date = clean_date(date)
    category = category.strip()
    if not category:
        raise LedgerError("분류를 입력하세요")
    price = parse_amount(amount)
    if kind == "수입":
        return Income(date, category, price, memo.strip())
    return Expense(date, category, price, memo.strip())


def find_index(text: str, count: int) -> int:
    """입력한 번호(1부터 시작)를 리스트의 인덱스로 바꾼다."""
    try:
        number = int(text)
    except ValueError:
        raise LedgerError("번호는 숫자로 입력하세요")
    if number < 1 or number > count:
        raise LedgerError("목록에 없는 번호입니다")
    return number - 1


def filter_by_month(transactions: list[Transaction], month: str) -> list[Transaction]:
    """해당하는 월(예: 2027-01)의 거래만 반환한다."""
    return [t for t in transactions if t.date[:7] == month]


def total(transactions: list[Transaction], kind: str) -> int:
    """종류(수입, 지출)에 해당하는 금액의 합계를 반환한다."""
    return sum([t.amount for t in transactions if t.kind() == kind])


def balance(transactions: list[Transaction]) -> int:
    """잔액(수입에서 지출을 뺀 금액)을 반환한다."""
    return sum([t.signed_amount() for t in transactions])


def total_by_category(transactions: list[Transaction]) -> dict[str, int]:
    """지출을 분류별로 더하여 딕셔너리로 반환한다."""
    totals = {}
    for t in transactions:
        if isinstance(t, Expense):
            totals[t.category] = totals.get(t.category, 0) + t.amount
    return totals

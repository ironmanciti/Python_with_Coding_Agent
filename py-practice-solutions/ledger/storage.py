# 가계부의 저장소: 거래 목록을 JSON 파일에 저장하고 읽는다
import json

from models import Expense, Income, Transaction

FILE_PATH = "ledger/ledger.json"


def to_dict(t: Transaction) -> dict:
    """거래 객체를 JSON 으로 저장할 딕셔너리로 바꾼다."""
    return {"kind": t.kind(), "date": t.date, "category": t.category,
            "amount": t.amount, "memo": t.memo}


def from_dict(data: dict) -> Transaction:
    """딕셔너리를 수입 또는 지출 객체로 바꾼다."""
    if data["kind"] == "수입":
        return Income(data["date"], data["category"], data["amount"], data["memo"])
    return Expense(data["date"], data["category"], data["amount"], data["memo"])


def save(transactions: list[Transaction], path: str = FILE_PATH) -> None:
    """거래 목록을 JSON 파일에 저장한다."""
    data = [to_dict(t) for t in transactions]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load(path: str = FILE_PATH) -> list[Transaction]:
    """JSON 파일에서 거래 목록을 읽는다. 파일이 없으면 빈 리스트를 반환한다."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    return [from_dict(item) for item in data]

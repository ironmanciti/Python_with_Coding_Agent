# 터미널 가계부의 메뉴
# 실행: python ledger/main.py
import service
import storage
from models import Transaction

MENU = "[1] 추가  [2] 목록  [3] 월별 집계  [4] 삭제  [0] 종료"
KINDS = {"1": "수입", "2": "지출"}


def add(transactions: list[Transaction]) -> None:
    """거래 한 건을 입력받아 추가하고 저장한다."""
    number = input("종류 (1: 수입, 2: 지출): ").strip()
    date = input("날짜 (예: 2027-01-15): ")
    category = input("분류 (예: 식비): ")
    amount = input("금액: ")
    memo = input("메모 (없으면 Enter): ")
    kind = KINDS.get(number, "")
    transaction = service.make_transaction(kind, date, category, amount, memo)
    transactions.append(transaction)
    storage.save(transactions)
    print(f"추가했습니다: {transaction}")


def show_list(transactions: list[Transaction]) -> None:
    """거래 목록을 번호와 함께 출력한다."""
    if not transactions:
        print("거래가 없습니다")
    for i, t in enumerate(transactions):
        print(f"{i + 1}. {t}")


def show_report(transactions: list[Transaction]) -> None:
    """월을 입력받아 수입, 지출, 잔액과 분류별 지출을 출력한다."""
    month = input("월 (예: 2027-01): ").strip()
    selected = service.filter_by_month(transactions, month)
    if not selected:
        print("해당하는 거래가 없습니다")
        return
    spent = service.total(selected, "지출")
    print(f"수입: {service.total(selected, '수입'):,}원")
    print(f"지출: {spent:,}원")
    print(f"잔액: {service.balance(selected):,}원")
    for category, amount in service.total_by_category(selected).items():
        print(f"- {category}: {amount:,}원 ({amount / spent * 100:.1f}%)")


def remove(transactions: list[Transaction]) -> None:
    """번호를 입력받아 거래를 삭제하고 저장한다."""
    show_list(transactions)
    if not transactions:
        return
    index = service.find_index(input("삭제할 번호: "), len(transactions))
    removed = transactions.pop(index)
    storage.save(transactions)
    print(f"삭제했습니다: {removed}")


def main() -> None:
    """종료를 선택할 때까지 메뉴를 반복한다."""
    transactions = storage.load()
    while True:
        print(MENU)
        choice = input("선택: ").strip()
        try:
            if choice == "1":
                add(transactions)
            elif choice == "2":
                show_list(transactions)
            elif choice == "3":
                show_report(transactions)
            elif choice == "4":
                remove(transactions)
            elif choice == "0":
                print("가계부를 종료합니다")
                break
            else:
                print("0 ~ 4 중에서 입력하세요")
        except service.LedgerError as e:
            print(f"오류: {e}")
        print()


if __name__ == "__main__":
    main()

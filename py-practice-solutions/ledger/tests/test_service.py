# service.py 의 테스트
import pytest
from models import Expense, Income, Transaction
from service import (LedgerError, balance, clean_date, filter_by_month, find_index,
                     make_transaction, parse_amount, total, total_by_category)


def make_sample() -> list[Transaction]:
    """테스트에 사용할 거래 목록을 만든다."""
    return [
        Income("2027-01-05", "급여", 3000000),
        Expense("2027-01-07", "식비", 12000),
        Expense("2027-01-20", "식비", 8000),
        Expense("2027-01-21", "교통", 1500),
        Expense("2027-02-02", "식비", 9000),
    ]


def test_parse_amount_removes_comma() -> None:
    assert parse_amount(" 12,000 ") == 12000


def test_parse_amount_with_text_raises_error() -> None:
    with pytest.raises(LedgerError):
        parse_amount("만원")


def test_parse_amount_with_zero_raises_error() -> None:
    with pytest.raises(LedgerError):
        parse_amount("0")


def test_clean_date_strips_spaces() -> None:
    assert clean_date(" 2027-01-15 ") == "2027-01-15"


def test_clean_date_with_wrong_format_raises_error() -> None:
    with pytest.raises(LedgerError):
        clean_date("2027/01/15")


def test_clean_date_with_wrong_month_raises_error() -> None:
    with pytest.raises(LedgerError):
        clean_date("2027-13-01")


def test_make_transaction_returns_expense() -> None:
    result = make_transaction("지출", "2027-01-07", "식비", "12,000", "점심")
    assert result == Expense("2027-01-07", "식비", 12000, "점심")


def test_make_transaction_without_category_raises_error() -> None:
    with pytest.raises(LedgerError):
        make_transaction("지출", "2027-01-07", "  ", "12,000")


def test_make_transaction_with_wrong_kind_raises_error() -> None:
    with pytest.raises(LedgerError):
        make_transaction("", "2027-01-07", "식비", "12,000")


def test_find_index() -> None:
    assert find_index("1", 3) == 0


def test_find_index_out_of_range_raises_error() -> None:
    with pytest.raises(LedgerError):
        find_index("4", 3)


def test_filter_by_month() -> None:
    assert len(filter_by_month(make_sample(), "2027-01")) == 4


def test_total() -> None:
    assert total(make_sample(), "지출") == 30500


def test_balance() -> None:
    assert balance(make_sample()) == 2969500


def test_total_by_category() -> None:
    assert total_by_category(make_sample()) == {"식비": 29000, "교통": 1500}

# service.py 의 테스트
import pytest
from service import TodoError, clean_title, count_left, filter_todos
from store import Todo


def test_clean_title_strips_spaces() -> None:
    assert clean_title("  우유 사기  ") == "우유 사기"


def test_empty_title_raises_error() -> None:
    with pytest.raises(TodoError):
        clean_title("")


def test_blank_title_raises_error() -> None:
    with pytest.raises(TodoError):
        clean_title("   ")


def test_title_with_50_chars_is_allowed() -> None:
    assert clean_title("가" * 50) == "가" * 50


def test_long_title_raises_error() -> None:
    with pytest.raises(TodoError):
        clean_title("가" * 51)


def test_count_left() -> None:
    todos = [Todo(1, "우유 사기", True), Todo(2, "운동하기")]
    assert count_left(todos) == 1


def test_count_left_with_empty_list() -> None:
    assert count_left([]) == 0


def make_todos() -> list[Todo]:
    return [Todo(1, "우유 사기", True), Todo(2, "운동하기"), Todo(3, "강의 자료 준비")]


def test_filter_all() -> None:
    todos = make_todos()
    assert filter_todos(todos, "전체") == todos


def test_filter_in_progress() -> None:
    result = filter_todos(make_todos(), "진행 중")
    assert [t.id for t in result] == [2, 3]


def test_filter_done() -> None:
    result = filter_todos(make_todos(), "완료")
    assert [t.id for t in result] == [1]

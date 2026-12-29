# 할 일 목록의 로직: 제목 검증, 남은 개수 계산, 보기 선택
from store import Todo

MAX_TITLE_LENGTH = 50


class TodoError(Exception):
    """입력이 규칙에 맞지 않을 때 발생시키는 예외"""
    pass


def clean_title(title: str) -> str:
    """앞뒤 공백을 제거한 제목을 반환한다. 규칙에 맞지 않으면 TodoError 를 발생시킨다."""
    title = title.strip()
    if not title:
        raise TodoError("할 일을 입력하세요")
    if len(title) > MAX_TITLE_LENGTH:
        raise TodoError("할 일은 50자 이하로 입력하세요")
    return title


def count_left(todos: list[Todo]) -> int:
    """완료하지 않은 할 일의 개수를 반환한다."""
    return len([t for t in todos if not t.completed])


def filter_todos(todos: list[Todo], status: str) -> list[Todo]:
    """보기 선택(전체, 진행 중, 완료)에 해당하는 할 일만 반환한다."""
    if status == "진행 중":
        return [t for t in todos if not t.completed]
    if status == "완료":
        return [t for t in todos if t.completed]
    return todos

# 할 일 저장소 (강사 제공 파일, 수정하지 않습니다)
# 할 일 데이터를 SQLite 파일(todo/todos.db)에 저장합니다.
# 명령은 저장소 루트(requirements.txt 가 있는 폴더)에서 실행합니다.
#
# 데이터를 처음 상태(빈 목록)로 되돌리기: python todo/store.py reset
import sqlite3
import sys
from dataclasses import dataclass

DB_PATH = "todo/todos.db"

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    completed INTEGER NOT NULL DEFAULT 0
)
"""


@dataclass
class Todo:
    id: int
    title: str
    completed: bool = False


def _create_table() -> None:
    """todos 테이블이 없으면 만든다."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(CREATE_TABLE)


def get_todos() -> list[Todo]:
    """전체 할 일 목록을 추가한 순서대로 반환한다."""
    _create_table()
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            "SELECT id, title, completed FROM todos ORDER BY id").fetchall()
    return [Todo(id=row[0], title=row[1], completed=bool(row[2])) for row in rows]


def add_todo(title: str) -> Todo:
    """할 일을 추가하고, 추가한 Todo 를 반환한다."""
    _create_table()
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute(
            "INSERT INTO todos (title) VALUES (?)", (title,))
        return Todo(id=cur.lastrowid, title=title)


def update_todo(todo_id: int, completed: bool) -> None:
    """할 일의 완료 여부를 바꾼다."""
    _create_table()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "UPDATE todos SET completed = ? WHERE id = ?", (int(completed), todo_id))


def delete_todo(todo_id: int) -> None:
    """할 일을 삭제한다."""
    _create_table()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))


def reset_todos() -> None:
    """모든 할 일을 지우고, id 를 다시 1부터 붙이게 한다."""
    _create_table()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("DELETE FROM todos")
        conn.execute("DELETE FROM sqlite_sequence WHERE name = 'todos'")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "reset":
        reset_todos()
        print("할 일 데이터를 처음 상태로 되돌렸습니다.")
    else:
        todos = get_todos()
        print(f"저장된 할 일: {len(todos)}개")
        for todo in todos:
            mark = "완료" if todo.completed else "진행 중"
            print(f"{todo.id}. {todo.title} ({mark})")

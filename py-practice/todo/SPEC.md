# 할 일 목록 웹 애플리케이션 명세

할 일 목록 웹 애플리케이션의 요구사항과 구현 순서를 적은 문서입니다. 제공 파일이므로 수정하지 않습니다.

앞부분은 무엇을 만드는지(기능, 입력 규칙, 함수, 화면)를, 마지막의 "구현 순서"는 어떤 순서로 만드는지를 적었습니다.

## 목적

Streamlit 으로 할 일을 추가하고, 완료 표시하고, 삭제하는 웹 애플리케이션을 만든다. 데이터는 제공된 저장소 모듈(`todo/store.py`)로 SQLite 파일에 저장한다.

## 기능과 완료 조건

| 기능 | 완료 조건 |
|---|---|
| 목록 표시 | 페이지를 열면 할 일 목록이 표시된다 |
| 할 일 추가 | 입력란에 제목을 쓰고 추가 버튼을 누르면 목록 끝에 표시된다. 입력란은 비워진다 |
| 입력 검증 | 공백만 입력하거나 50자를 넘으면 추가하지 않고 오류 메시지를 표시한다 |
| 완료 표시 | 항목의 체크박스를 누르면 완료 상태가 바뀐다 |
| 삭제 | 항목의 삭제 버튼을 누르면 목록에서 사라진다 |
| 남은 개수 | 완료하지 않은 할 일의 개수가 "남은 할 일 N개"로 표시된다 |
| 보기 선택 | 전체, 진행 중, 완료 중 하나를 선택하면 해당하는 할 일만 표시된다 |
| 데이터 유지 | 서버를 다시 시작해도 할 일 목록이 남아 있다 |

보기 선택은 5단계에서 구현한다.

## 입력 규칙

- 제목 앞뒤의 공백은 제거한다.
- 제목이 비어 있거나 공백만 있으면 추가하지 않는다. 오류 메시지: "할 일을 입력하세요"
- 제목은 50자 이하이다. 51자 이상이면 추가하지 않는다. 오류 메시지: "할 일은 50자 이하로 입력하세요"
- 글자 수는 공백을 제거한 뒤의 제목으로 센다.

## 파일 구성

| 파일 | 역할 | 구분 |
|---|---|---|
| `todo/store.py` | 저장소. 할 일 조회, 추가, 수정, 삭제 (SQLite 파일 `todo/todos.db`) | 제공 |
| `todo/service.py` | 로직. 제목 검증, 남은 개수 계산, 보기 선택 | 생성 |
| `todo/tests/test_service.py` | service.py 의 테스트 (pytest) | 생성 |
| `todo/app.py` | Streamlit 화면. store 모듈과 service 모듈의 함수를 호출한다 | 생성 |

- app.py 는 `import service`, `import store` 로 두 모듈을 가져온다.
- service.py 와 테스트는 `from store import Todo` 로 Todo 를 가져온다.
- service.py 에서는 streamlit 을 import 하지 않는다. service.py 의 함수는 store 모듈의 함수(데이터베이스)를 호출하지 않는다.

## 저장소 (store.py, 제공)

| 이름 | 하는 일 |
|---|---|
| `Todo` | 할 일 한 개. `@dataclass` 로 정의되어 있으며 속성은 `id: int`, `title: str`, `completed: bool = False` |
| `get_todos() -> list[Todo]` | 전체 목록을 추가한 순서대로 반환한다 |
| `add_todo(title: str) -> Todo` | 할 일을 추가하고, 추가한 Todo 를 반환한다. id 는 데이터베이스가 1부터 차례로 붙인다 |
| `update_todo(todo_id: int, completed: bool) -> None` | 완료 여부를 바꾼다 |
| `delete_todo(todo_id: int) -> None` | 할 일을 삭제한다 |

store.py 는 제목을 검증하지 않는다. 제목은 service.py 의 `clean_title` 로 검증한 뒤 `add_todo` 에 전달한다.

## 함수 명세 (service.py)

| 이름 | 매개변수와 반환 | 동작 |
|---|---|---|
| `MAX_TITLE_LENGTH` | 상수 `50` | 제목의 최대 글자 수 |
| `TodoError` | `Exception` 을 상속한 예외 클래스 | 입력이 규칙에 맞지 않을 때 발생시킨다 |
| `clean_title` | `(title: str) -> str` | 앞뒤 공백을 제거한 제목을 반환한다. 비어 있으면 `TodoError("할 일을 입력하세요")`, 50자를 넘으면 `TodoError("할 일은 50자 이하로 입력하세요")` 를 발생시킨다 |
| `count_left` | `(todos: list[Todo]) -> int` | 완료하지 않은 할 일의 개수를 반환한다 |
| `filter_todos` (5단계) | `(todos: list[Todo], status: str) -> list[Todo]` | status 가 "진행 중"이면 완료하지 않은 할 일만, "완료"이면 완료한 할 일만, "전체"이면 전체 목록을 반환한다. 원래 리스트는 바꾸지 않는다 |

## 화면 구성 (Streamlit 위젯)

화면은 아래 순서로 만든다. 그림은 할 일이 3개 있고 그중 1개를 완료한 상태이다.

```
할 일 목록
할 일
[ 할 일을 입력하세요                              ]
[ 추가 ]
(오류 메시지)
보기   ◉ 전체   ○ 진행 중   ○ 완료
[ ] 우유 사기                                 [ 삭제 ]
[✓] 강의 자료 준비                             [ 삭제 ]
[ ] 운동하기                                  [ 삭제 ]
남은 할 일 2개
```

| 순서 | 요소 | Streamlit 위젯과 문구 |
|---|---|---|
| 1 | 제목 | `st.title("할 일 목록")` |
| 2 | 입력 폼 | `st.form("todo-form", clear_on_submit=True)` |
| 3 | 제목 입력란 (폼 안) | `st.text_input("할 일", placeholder="할 일을 입력하세요")` |
| 4 | 추가 버튼 (폼 안) | `st.form_submit_button("추가")` |
| 5 | 오류 메시지 | 폼 바로 아래에 `st.error(메시지)`. 오류가 없으면 표시하지 않는다 |
| 6 | 보기 선택 (5단계) | `st.radio("보기", ["전체", "진행 중", "완료"], horizontal=True)` |
| 7 | 항목 한 줄 | `st.columns([5, 1])` 로 나눈 두 열. 왼쪽 열에 완료 체크박스, 오른쪽 열에 삭제 버튼 |
| 8 | 완료 체크박스 | `checkbox(제목, value=완료 여부, key=f"done-{id}")` |
| 9 | 삭제 버튼 | `button("삭제", key=f"delete-{id}")` |
| 10 | 남은 개수 | 목록 아래에 `st.caption(f"남은 할 일 {개수}개")` |

- 화면은 Streamlit 의 기본 모양을 그대로 사용한다. CSS, HTML, `st.markdown` 의 꾸밈, 아이콘, 사이드바를 추가하지 않는다.
- 위젯의 key 는 할 일의 id 로 만든다. 목록에서의 순번(인덱스)으로 만들지 않는다.
- 저장소의 데이터를 바꾼 뒤(완료 표시, 삭제)에는 `st.rerun()` 으로 화면을 다시 그린다.
- 남은 개수는 보기 선택과 관계없이 전체 목록으로 계산한다.

## 범위에서 제외하는 것

- 로그인, 사용자 구분
- 마감일, 우선순위
- 할 일의 제목 수정
- 할 일의 순서 바꾸기
- 웹 API (FastAPI 등), 배포

## 구현 순서

다섯 단계로 나누어 구현합니다. 단계마다 `todo/PROMPTS.md` 의 표준 프롬프트로 요청하고, 완료 조건을 직접 확인한 뒤 다음 단계로 넘어갑니다.

| 단계 | 내용 | 만들거나 고치는 파일 |
|---|---|---|
| 1 | 로직: 제목 검증, 남은 개수 | service.py |
| 2 | 로직 테스트 | tests/test_service.py |
| 3 | 화면: 목록과 추가 | app.py |
| 4 | 화면: 완료 표시와 삭제 | app.py |
| 5 | 보기 선택 추가 | service.py, tests/test_service.py, app.py |

실행 명령 (저장소 루트에서 실행)

- 화면: `streamlit run todo/app.py` (http://localhost:8501)
- 테스트: `pytest todo`
- 데이터 초기화: `python todo/store.py reset`

### 1단계: 로직

- 파일: `todo/service.py`
- 만들 것: `MAX_TITLE_LENGTH`, `TodoError`, `clean_title`, `count_left` ("함수 명세" 참고)
- `clean_title` 은 가드 절로 작성한다. 공백을 제거한 뒤 비어 있는지 먼저 확인하고, 그다음 길이를 확인한다
- `count_left` 는 리스트 컴프리헨션과 `len` 으로 작성한다
- 하지 않는 것: 화면, 테스트, `filter_todos`
- 완료 조건: `clean_title("  우유  ")` 은 `"우유"` 를 반환하고, 공백만 있으면 `TodoError` 가 발생한다

### 2단계: 로직 테스트

- 파일: `todo/tests/test_service.py`
- pytest 로 1단계의 함수를 테스트한다. 테스트 함수의 이름은 `test_` 로 시작하고, 무엇을 확인하는지 알 수 있게 짓는다
- 테스트할 것: 앞뒤 공백 제거, 빈 문자열, 공백만 있는 제목, 50자 (추가됨), 51자 (TodoError), 완료하지 않은 할 일의 개수, 빈 목록의 개수 (0)
- 예외는 `pytest.raises(TodoError)` 로 확인한다
- 테스트에 사용할 할 일은 `Todo(1, "우유 사기", True)` 처럼 직접 만든다. store 모듈의 함수(데이터베이스)는 호출하지 않는다
- 하지 않는 것: service.py 수정
- 완료 조건: 저장소 루트에서 `pytest todo` 를 실행하면 모든 테스트가 통과한다

### 3단계: 화면 (목록과 추가)

- 파일: `todo/app.py`
- "화면 구성"의 1 ~ 5, 10 을 만든다
- 폼을 제출하면 `service.clean_title` 로 제목을 검증한 뒤 `store.add_todo` 로 추가한다. `TodoError` 가 발생하면 `try` / `except ... as e` 로 잡아 `st.error(str(e))` 로 표시한다
- 목록은 `store.get_todos()` 로 불러와 `st.write(todo.title)` 로 한 줄씩 표시한다
- 남은 개수는 `service.count_left` 로 계산한다
- 하지 않는 것: 완료 표시, 삭제, 보기 선택. service.py 수정
- 완료 조건
  - `streamlit run todo/app.py` 로 실행하여 제목을 입력하고 추가하면 목록 끝에 표시되고 입력란이 비워진다
  - 공백만 입력하면 "할 일을 입력하세요" 가 표시되고 추가되지 않는다
  - 서버를 다시 시작해도 목록이 남아 있다

### 4단계: 화면 (완료 표시와 삭제)

- 파일: `todo/app.py`
- 3단계의 목록 표시 부분을 "화면 구성"의 7 ~ 9 로 바꾼다
- 체크박스의 값이 할 일의 완료 여부와 다르면 `store.update_todo(todo.id, completed=done)` 를 호출한 뒤 `st.rerun()` 을 호출한다
- 삭제 버튼을 누르면 `store.delete_todo(todo.id)` 를 호출한 뒤 `st.rerun()` 을 호출한다
- 하지 않는 것: 보기 선택. service.py 와 store.py 수정
- 완료 조건
  - 체크박스를 누르면 완료 상태가 바뀌고 남은 개수가 바뀐다
  - 삭제 버튼을 누르면 그 항목만 목록에서 사라진다
  - Ctrl + C 로 종료한 뒤 다시 실행해도 할 일 목록과 완료 상태가 그대로 남아 있다

### 5단계: 보기 선택 추가

- 파일: `todo/service.py`, `todo/tests/test_service.py`, `todo/app.py`
- service.py 에 `filter_todos` 를 추가한다 ("함수 명세" 참고). 조건이 있는 리스트 컴프리헨션으로 작성한다
- test_service.py 에 `filter_todos` 의 테스트를 추가한다. "전체", "진행 중", "완료" 세 경우를 확인한다
- app.py 에 "화면 구성"의 6 (보기 선택)을 목록 위에 추가하고, `service.filter_todos` 의 결과로 목록을 표시한다
- 하지 않는 것: store.py 수정, 1 ~ 4단계에서 만든 함수의 동작 변경
- 완료 조건
  - `pytest todo` 가 모두 통과한다
  - 보기를 바꾸면 해당하는 할 일만 표시된다
  - 보기를 바꿔도 남은 개수는 전체 기준으로 표시된다

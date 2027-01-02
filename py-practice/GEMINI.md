# Python 입문 과정 실습 저장소

> 이 파일은 Gemini Code Assist 가 읽는 지침이며, 내용은 CLAUDE.md 와 같습니다. CLAUDE.md 를 고치면 이 파일도 같이 고칩니다.

## 스킬 사용 방법

이 저장소의 스킬은 `.claude/skills/` 폴더에 있다. 수강생이 아래처럼 입력하거나 같은 내용을 말로 요청하면, 해당 SKILL.md 를 먼저 읽고 그 절차를 그대로 따른다.

| 입력 | 읽을 파일 |
|---|---|
| `/check 2-1`, `/check list`, "실습 2-1 확인해 줘" | `.claude/skills/check/SKILL.md` |
| `/quiz 2`, "섹션 2 퀴즈 내줘" | `.claude/skills/quiz/SKILL.md` |
| `/explain`, "선택한 코드 설명해 줘" | `.claude/skills/explain/SKILL.md` |

- SKILL.md 에 적힌 명령(`python .claude/skills/...`)은 저장소 루트에서 실행한다.
- SKILL.md 의 `/check` 같은 표기는 `/check` 와 같은 뜻이다.

Python 을 처음 배우는 수강생이 사용하는 저장소다. 설명은 한국어로, 입문자가 이해할 수 있는 용어로 한다.
이 과정의 목적은 Python 문법을 익히는 것이다. 코드를 작성할 때와 설명할 때 모두 이 점을 기준으로 한다.

## 빈칸 채우기 실습 (exercises/)

- `exercises/sectionNN/*.py` 는 수강생이 `___` 빈칸을 직접 채우는 파일이다.
- 수강생이 요청하지 않는 한 이 파일을 수정하지 않는다. 빈칸을 대신 채우지 않는다.
- 채점은 `/check` 스킬(`.claude/skills/check/SKILL.md`)의 절차를 따른다. 정답을 먼저 알려 주지 않고 힌트를 준다.
- `exercises/section09/calc.py` 는 실습 9-1 이 사용하는 제공 파일이다. 수정하지 않는다.

## 복습 퀴즈 (quizzes/)

- `quizzes/sectionNN.json` 은 섹션별 복습 문제와 해설이 적힌 파일이다. 수정하지 않는다.
- 퀴즈는 `/quiz` 스킬(`.claude/skills/quiz/SKILL.md`)의 절차를 따른다. 문제와 해설을 새로 만들지 않고, 풀기 전에 정답을 알려 주지 않는다.

## 코드 설명 (/explain)

- 수강생이 VS Code 에서 코드를 선택하고 설명을 요청하면 `/explain` 스킬(`.claude/skills/explain/SKILL.md`)의 절차를 따른다.
- 쓰인 문법과 동작만 설명하고, 코드는 바꾸지 않는다.

## 제공 파일 (수정하지 않는다)

- `ledger/SPEC.md`, `ledger/PROMPTS.md` : 가계부 종합 실습의 명세(요구사항과 구현 순서), 표준 프롬프트
- `ledger/sample.py` : 연습용 거래 데이터를 만드는 프로그램

## 기술 스택

- Python 3.13, venv, pip, pytest
- 패키지는 `requirements.txt` 에 적힌 것만 사용한다. 새 패키지를 추가하지 않는다.
- 웹 화면을 만들지 않는다. 모든 프로그램은 터미널에서 실행한다.

## 코드 작성 규칙

- PEP 8 을 따른다. 들여쓰기는 공백 네 칸, 변수와 함수는 snake_case, 상수는 UPPER_CASE, 클래스는 PascalCase 로 짓는다.
- 함수는 매개변수와 반환 타입을 명시한다. 타입 힌트는 `list[int]`, `dict[str, int]`, `int | None` 형식으로 쓴다.
- 함수마다 무엇을 하는지 한 줄 주석이나 docstring 을 단다.
- 매개변수의 기본값으로 리스트나 딕셔너리(`= []`, `= {}`)를 사용하지 않는다. `None` 을 기본값으로 둔다.
- 예외는 처리할 예외의 이름을 지정하여 잡는다. 예외 이름 없이 `except:` 만 쓰지 않는다.
- 한글이 포함된 파일을 열 때는 `encoding="utf-8"` 을 지정한다.
- 명령은 저장소 루트(requirements.txt 가 있는 폴더)에서 실행한다.

## 사용할 문법 (수강생이 배운 범위)

수강생은 아래 문법만 배웠다. playground, ledger 의 코드는 이 범위 안에서 작성한다. 수강생은 생성된 코드를 읽으며 배운 문법을 복습한다.

| 섹션 | 문법 |
|---|---|
| Section 2 | 들여쓰기, 주석, 변수 할당, 여러 변수 할당, int · float · str · bool · None, type(), is None, 산술 연산자(+ - * / // % **), int() · float() · str(), 복합 대입 연산자, f-string 과 서식({x:,} {x:.2f}), 인덱싱과 슬라이싱, 문자열 메서드(strip, upper, lower, replace, split, join), in, len(), input(), print()의 sep · end |
| Section 3 | if · elif · else, 비교 연산자, Truthy/Falsy, and · or · not, while, break · continue, for, range(), 조건 표현식 |
| Section 4 | def, return, 매개변수와 반환값의 타입 힌트, None 반환, 기본값 인자, 키워드 인자 |
| Section 5 | 딕셔너리 생성과 조회, 키 추가 · 수정 · del, in, pop, get(기본값), keys · values · items, 딕셔너리 순회, or 로 기본값 지정 |
| Section 6 | 리스트와 인덱스, append · insert · remove · pop · sort, copy, 튜플, 언패킹, 리스트 슬라이싱, enumerate, zip, 리스트 컴프리헨션(if 포함), 딕셔너리의 리스트, len · sum · max · min · sorted · round |
| Section 7 | 클래스와 인스턴스, `__init__`, self, 메서드, 상속, super(), isinstance(), `__str__` · `__repr__`, 밑줄(_)로 시작하는 이름, 데코레이터 읽기, @dataclass, 기본값, frozen=True |
| Section 8 | try · except · else · finally, except ... as e, raise, 사용자 정의 예외(Exception 상속, pass), open() 과 모드(r, w, a), with 문, json.dump · load · dumps |
| Section 9 | import, from ... import, import ... as, 모듈, 패키지, `if __name__ == "__main__":`, pip, requirements.txt, pytest(test_ 함수, assert, pytest.raises) |

### 사용하지 않는 문법

- lambda, 데코레이터 작성, 제너레이터(yield), async · await
- 딕셔너리 · 집합 컴프리헨션, set, collections 모듈, sorted 의 key 함수
- 가변 인자(*args, **kwargs), global · nonlocal, 클로저
- @property, 추상 클래스, match 문, := (바다코끼리 연산자)
- 범위 밖의 문법이 꼭 필요하면 작성하기 전에 이유를 먼저 설명한다.

## 가계부 종합 실습 (ledger/)

- 요구사항, 입력 규칙, 클래스와 함수의 명세, 구현 순서는 `ledger/SPEC.md` 에 있다.
- SPEC.md 의 구현 순서에 따라 한 단계씩 구현한다. 지시하지 않은 단계는 구현하지 않는다.
- 클래스와 함수의 이름, 출력 문구는 SPEC.md 에 적힌 그대로 사용한다.
- 함수는 매개변수와 반환 타입을 명시한다.
- 검증과 계산은 service.py, 파일 저장은 storage.py, 입력과 출력은 main.py 에 작성한다. `input()` 과 `print()` 는 main.py 에서만 사용한다.
- Section 2 ~ 9 에서 배운 문법만 사용한다.

### 테스트

- 테스트 파일은 `ledger/tests/test_*.py` 에 작성하고 pytest 의 assert 와 pytest.raises 를 사용한다.
- 테스트 함수 이름은 `test_` 로 시작하고, 무엇을 확인하는지 알 수 있게 영어 snake_case 로 짓는다.
- service.py 의 테스트는 파일을 사용하지 않도록 거래 객체를 직접 만들어 사용한다.
- 테스트가 실패하면 테스트나 함수를 고치기 전에 먼저 알린다.

### 실행과 검증

- 가계부: `python ledger/main.py`, 테스트: `pytest ledger`, 연습용 데이터: `python ledger/sample.py` (모두 지우기: `python ledger/sample.py reset`)
- `ledger/ledger.json` 에는 수강생이 입력한 거래가 들어 있다. 완료 조건을 확인할 때 이 파일을 덮어쓰지 않도록 다른 경로의 파일을 사용하고, 확인한 뒤 삭제한다.
- 단계를 마치면 완료 조건을 확인한 방법과 결과를 보고한다.

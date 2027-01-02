# AI 코딩 에이전트를 활용한 Python 프로그래밍 입문 - 실습 코드

## 준비

Python 3.13 을 사용합니다. 이 폴더(requirements.txt 가 있는 폴더)를 VS Code 로 열고, VS Code 의 터미널에서 실행합니다.

```
py -3.13 -m venv .venv          (Windows)
python3.13 -m venv .venv        (macOS)

.venv\Scripts\activate          (Windows)
source .venv/bin/activate       (macOS)

python --version
pip install -r requirements.txt
```

- 가상 환경(`.venv`)은 이 폴더 안, requirements.txt 와 같은 위치에 만듭니다. 만들기는 처음 한 번만 실행합니다.
- 활성화는 터미널을 새로 열 때마다 실행합니다. 활성화되면 프롬프트 앞에 `(.venv)` 가 표시됩니다.
- `python --version` 의 결과가 3.13 으로 시작하는지 확인한 뒤 패키지를 설치합니다.
- VS Code 는 `.venv` 의 Python 을 자동으로 선택하고, 새로 여는 터미널에서 가상 환경을 활성화합니다. 선택되지 않으면 Ctrl+Shift+P → "Python: Select Interpreter" 에서 `.venv` 의 Python 을 선택합니다.

## 폴더 구성

| 폴더 · 파일 | 내용 | 사용하는 섹션 |
|---|---|---|
| `playground/` | 자유롭게 코드를 작성하고 실행하는 곳 (채점하지 않습니다) | 1 ~ 9 |
| `exercises/sectionNN/` | 빈칸 채우기 실습 파일 (`/check` 로 채점합니다) | 2 ~ 9 |
| `quizzes/` | 섹션별 복습 퀴즈 문제 (`/quiz` 로 풉니다) | 2 ~ 6 |
| `ledger/` | 터미널 가계부 종합 실습 (명세, 표준 프롬프트, 연습용 데이터) | 10 |
| `.claude/skills/` | `/check`, `/quiz`, `/explain` 스킬 | 전체 |
| `CLAUDE.md` · `AGENTS.md` · `GEMINI.md` | AI 코딩 도구가 이 프로젝트에서 따르는 지침 | 전체 |
| `requirements.txt` · `.venv/` | 패키지 목록과 가상 환경 (`.venv` 는 `venv` 명령으로 만듭니다) | 전체 |

## 명령

| 명령 | 동작 |
|---|---|
| `python playground/hello.py` | 파일 하나를 실행 |
| `python ledger/main.py` | 터미널 가계부 실행 |
| `pytest ledger` | 터미널 가계부의 테스트 실행 |
| `python ledger/sample.py` | 연습용 거래 8건 만들기 (모두 지우기: `python ledger/sample.py reset`) |

명령은 모두 이 폴더(requirements.txt 가 있는 폴더)에서 실행합니다.

## 빈칸 채우기 실습

1. `exercises/sectionNN/` 폴더에서 실습 파일을 엽니다.
2. 파일 앞부분의 빈칸 힌트를 읽고, `___` 로 표시된 빈칸을 채운 뒤 저장합니다.
3. AI 코딩 도구의 입력란에 `/check 2-1` 처럼 입력합니다. (섹션 2의 실습 1)
4. 틀린 빈칸은 힌트를 읽고 고친 뒤 다시 `/check` 를 입력합니다.

실습 목록은 `/check list` 로 볼 수 있습니다. 파일 끝의 `기대 출력` 은 빈칸을 모두 맞게 채웠을 때의 출력입니다.

| 섹션 | 실습 |
|---|---|
| 2 | 2-1 변수 · 자료형 · 연산자, 2-2 문자열과 입출력 |
| 3 | 3-1 조건문, 3-2 반복문 |
| 4 | 4-1 함수 기초, 4-2 기본값 인자와 키워드 인자 |
| 5 | 5-1 딕셔너리와 키 추가 · 수정 · 삭제, 5-2 딕셔너리 메서드 · 순회 · None 처리 |
| 6 | 6-1 리스트와 튜플, 6-2 순회 · 컴프리헨션 · 내장 함수 |
| 7 | 7-1 클래스와 상속, 7-2 특수 메서드와 dataclass |
| 8 | 8-1 예외 처리와 파일 입출력, 8-2 파일과 JSON |
| 9 | 9-1 모듈과 import |

## 종합 실습: 터미널 가계부

Section 2 ~ 9 의 문법을 모두 사용하여 수입과 지출을 기록하는 가계부를 만듭니다.

1. `ledger/SPEC.md` 를 읽습니다.
2. `ledger/PROMPTS.md` 의 프롬프트를 1단계부터 차례로 입력하여 구현합니다.
3. 단계마다 완료 조건을 확인하고, 생성된 코드에서 배운 문법을 찾아 읽습니다.

## 복습 퀴즈

1. AI 코딩 도구의 입력란에 `/quiz 2` 처럼 입력합니다. (섹션 2의 퀴즈)
2. 문제가 하나씩 나오면 `A`, `B`, `C` 중 하나로 답합니다.
3. 틀리면 이유를 읽고 한 번 더 풉니다. 두 번 틀리면 정답과 해설이 나옵니다.
4. 풀지 않을 문제는 `통과`, 중간에 그만두려면 `종료` 를 입력합니다. 다음에 같은 섹션을 입력하면 이어서 풀 수 있습니다.

섹션 번호 없이 `/quiz` 만 입력하면 섹션 목록이 나옵니다. 문제는 Section 2 ~ 6에 섹션별로 5 ~ 7개 있습니다.

## 코드 설명 듣기

1. VS Code 에서 설명을 듣고 싶은 코드를 드래그하여 선택합니다.
2. Alt+K (Mac 은 Option+K) 를 누릅니다. 입력란에 `@파일#줄-줄` 이 들어갑니다.
3. 이어서 `/explain` 을 입력합니다.
4. 쓰인 문법과 동작이 한 줄씩 설명됩니다. 더 궁금한 점은 이어서 질문합니다.

`/explain` 은 코드를 바꾸지 않습니다. 빈칸 실습 파일의 빈칸은 설명하지 않으므로 `/check` 로 확인합니다.

## AI 코딩 도구별 입력 방법

| 도구 | 지침 파일 | 스킬 입력 |
|---|---|---|
| Claude Code | `CLAUDE.md` | `/check 2-1`, `/quiz 2`, `/explain` |
| Codex | `AGENTS.md` | `$check 2-1`, `$quiz 2`, `$explain` |
| Gemini Code Assist | `GEMINI.md` | `/check 2-1`, `/quiz 2`, `/explain` |

"실습 2-1 확인해 줘", "섹션 2 퀴즈 내줘"처럼 말로 요청해도 됩니다.

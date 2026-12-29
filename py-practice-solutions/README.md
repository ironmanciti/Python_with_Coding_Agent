# 실습 정답

`py-practice` 의 정답과 AI 코딩 도구가 생성하는 코드의 예입니다. 실습 문제를 직접 풀어 본 다음에 참고하시기 바랍니다.

| 폴더 · 파일 | 내용 |
|---|---|
| `section02/` ~ `section09/` | 빈칸 채우기 실습의 정답 (`py-practice/exercises/` 와 같은 구조) |
| `playground/receipt.py` | Section 2 실전 응용 문제: 영수증 계산기 (AI가 작성하는 코드의 예) |
| `examples/grade_app.py` | Section 10 실습 1: 학점 계산기 |
| `examples/memo_app_step2.py` | Section 10 실습 2: 메모 목록 (폼과 삭제 버튼을 추가하기 전) |
| `examples/memo_app.py` | Section 10 실습 3: 메모 목록 완성 |
| `todo/service.py` | Section 11 1 · 5단계: 로직 |
| `todo/tests/test_service.py` | Section 11 2 · 5단계: 로직 테스트 |
| `todo/app.py` | Section 11 3 ~ 5단계: Streamlit 화면 (5단계까지 완료한 상태) |

## 정답 확인 방법

`py-practice` 를 복사한 폴더에 이 폴더의 파일을 덮어쓴 뒤 실행합니다.

- `section02/` ~ `section09/` → `exercises/` 에 복사하고 `/check 2-1` 등으로 확인하면 모두 통과합니다.
- `playground/` → `playground/` 에 복사하고 `python playground/receipt.py` 로 실행합니다.
- `todo/` → `todo/` 에 복사하고 `pytest todo` (10개 통과), `streamlit run todo/app.py` 로 확인합니다.

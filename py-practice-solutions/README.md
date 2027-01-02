# 실습 정답

`py-practice` 의 정답과 AI 코딩 도구가 생성하는 코드의 예입니다. 실습 문제를 직접 풀어 본 다음에 참고하시기 바랍니다.

| 폴더 · 파일 | 내용 |
|---|---|
| `section02/` ~ `section09/` | 빈칸 채우기 실습의 정답 (`py-practice/exercises/` 와 같은 구조) |
| `playground/receipt.py` | Section 2 실전 응용 문제: 영수증 계산기 (AI가 작성하는 코드의 예) |
| `ledger/models.py` | Section 10 1단계: 거래 클래스 |
| `ledger/service.py` | Section 10 2단계: 로직 |
| `ledger/tests/test_service.py` | Section 10 3단계: 로직 테스트 |
| `ledger/storage.py` | Section 10 4단계: 저장소 |
| `ledger/main.py` | Section 10 5단계: 메뉴 |

## 정답 확인 방법

`py-practice` 를 복사한 폴더에 이 폴더의 파일을 덮어쓴 뒤 실행합니다.

- `section02/` ~ `section09/` → `exercises/` 에 복사하고 `/check 2-1` 등으로 확인하면 모두 통과합니다.
- `playground/` → `playground/` 에 복사하고 `python playground/receipt.py` 로 실행합니다.
- `ledger/` → `ledger/` 에 복사하고 `pytest ledger` (15개 통과), `python ledger/main.py` 로 확인합니다.

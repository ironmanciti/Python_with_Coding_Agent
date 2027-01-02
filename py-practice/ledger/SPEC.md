# 터미널 가계부 명세

터미널 가계부의 요구사항과 구현 순서를 적은 문서입니다. 제공 파일이므로 수정하지 않습니다.

앞부분은 무엇을 만드는지(기능, 입력 규칙, 클래스와 함수, 메뉴)를, 뒷부분의 "구현 순서"는 어떤 순서로 만드는지를 적었습니다.

## 목적

터미널에서 수입과 지출을 기록하고, 월별로 집계하는 가계부를 만든다. Section 2 ~ 9 에서 배운 문법을 하나의 프로그램에서 함께 사용하며 복습한다. 거래는 JSON 파일(`ledger/ledger.json`)에 저장한다.

## 기능과 완료 조건

| 기능 | 완료 조건 |
|---|---|
| 추가 | 종류, 날짜, 분류, 금액, 메모를 입력하면 거래가 추가되고 내용이 출력된다 |
| 목록 | 거래가 번호와 함께 출력된다. 거래가 없으면 "거래가 없습니다" 가 출력된다 |
| 월별 집계 | 월을 입력하면 수입, 지출, 잔액과 분류별 지출의 금액과 비율이 출력된다 |
| 삭제 | 번호를 입력하면 그 거래만 삭제된다 |
| 입력 검증 | 입력이 규칙에 맞지 않으면 "오류: 메시지" 가 출력되고, 프로그램은 종료되지 않는다 |
| 데이터 유지 | 프로그램을 종료한 뒤 다시 실행해도 거래가 남아 있다 |

## 입력 규칙

| 항목 | 규칙 | 오류 메시지 |
|---|---|---|
| 종류 | 1(수입) 또는 2(지출) | 종류는 1 또는 2 로 입력하세요 |
| 날짜 | `2027-01-15` 형식. 공백은 제거한다 | 날짜는 2027-01-15 형식으로 입력하세요 |
| 날짜의 월과 일 | 월은 1 ~ 12, 일은 1 ~ 31. 2월 31일처럼 월마다 다른 일수는 확인하지 않는다 | 월은 1 ~ 12, 일은 1 ~ 31 로 입력하세요 |
| 분류 | 앞뒤 공백을 제거한 뒤 비어 있지 않아야 한다 | 분류를 입력하세요 |
| 금액 | 숫자. 쉼표와 공백은 제거한다 | 금액은 숫자로 입력하세요 |
| 금액의 범위 | 0보다 커야 한다 | 금액은 0보다 커야 합니다 |
| 메모 | 입력하지 않아도 된다. 앞뒤 공백을 제거한다 | (없음) |
| 삭제할 번호 | 숫자 | 번호는 숫자로 입력하세요 |
| 삭제할 번호의 범위 | 1부터 거래의 개수까지 | 목록에 없는 번호입니다 |

## 파일 구성

| 파일 | 역할 | 구분 |
|---|---|---|
| `ledger/models.py` | 거래 클래스 | 생성 |
| `ledger/service.py` | 로직. 입력 검증, 월별 선택, 집계 | 생성 |
| `ledger/tests/test_service.py` | service.py 의 테스트 (pytest) | 생성 |
| `ledger/storage.py` | 저장소. JSON 파일 저장과 읽기 | 생성 |
| `ledger/main.py` | 메뉴. 입력과 출력 | 생성 |
| `ledger/sample.py` | 연습용 거래 데이터를 만드는 프로그램 | 제공 |

- `input()` 과 `print()` 는 main.py 에서만 사용한다.
- 파일을 열고 닫는 코드는 storage.py 에만 작성한다.

## 클래스 명세 (models.py)

| 이름 | 내용 |
|---|---|
| `Transaction` | `@dataclass`. 속성은 `date: str`, `category: str`, `amount: int`, `memo: str = ""` |
| `Income`, `Expense` | `Transaction` 을 상속한 수입, 지출 클래스 |

| 메서드 | Transaction | Income | Expense |
|---|---|---|---|
| `kind() -> str` | `"거래"` | `"수입"` | `"지출"` |
| `signed_amount() -> int` | 금액 | (상속) | 금액의 음수 |
| `__str__() -> str` | `2027-01-07 [지출] 식비 12,000원 점심` 형식. 메모가 없으면 끝의 공백을 제거한다 | (상속) | (상속) |

## 함수 명세 (service.py)

| 이름 | 매개변수와 반환 | 동작 |
|---|---|---|
| `LedgerError` | `Exception` 을 상속한 예외 클래스 | 입력이 규칙에 맞지 않을 때 "입력 규칙"의 오류 메시지로 발생시킨다 |
| `parse_amount` | `(text: str) -> int` | 금액을 정수로 변환하여 반환한다 |
| `clean_date` | `(text: str) -> str` | 날짜를 확인하고 공백을 제거하여 반환한다 |
| `make_transaction` | `(kind: str, date: str, category: str, amount: str, memo: str = "") -> Transaction` | 종류, 날짜, 분류, 금액을 검증한 뒤 kind 가 "수입"이면 `Income`, "지출"이면 `Expense` 객체를 반환한다 |
| `find_index` | `(text: str, count: int) -> int` | 1부터 시작하는 번호를 리스트의 인덱스로 바꾸어 반환한다 |
| `filter_by_month` | `(transactions: list[Transaction], month: str) -> list[Transaction]` | 날짜가 month(예: "2027-01")로 시작하는 거래만 반환한다 |
| `total` | `(transactions: list[Transaction], kind: str) -> int` | 종류가 kind 인 거래의 금액 합계를 반환한다 |
| `balance` | `(transactions: list[Transaction]) -> int` | `signed_amount()` 의 합계를 반환한다 |
| `total_by_category` | `(transactions: list[Transaction]) -> dict[str, int]` | 지출만 분류별로 더한 딕셔너리를 반환한다 |

## 함수 명세 (storage.py)

| 이름 | 매개변수와 반환 | 동작 |
|---|---|---|
| `FILE_PATH` | 상수 `"ledger/ledger.json"` | 저장할 파일의 경로 |
| `to_dict` | `(t: Transaction) -> dict` | 거래 객체를 `kind`, `date`, `category`, `amount`, `memo` 키가 있는 딕셔너리로 바꾼다 |
| `from_dict` | `(data: dict) -> Transaction` | 딕셔너리를 `Income` 또는 `Expense` 객체로 바꾼다 |
| `save` | `(transactions: list[Transaction], path: str = FILE_PATH) -> None` | 거래 목록을 JSON 파일에 저장한다. `ensure_ascii=False`, `indent=2` 를 지정한다 |
| `load` | `(path: str = FILE_PATH) -> list[Transaction]` | JSON 파일에서 거래 목록을 읽는다. 파일이 없으면 빈 리스트를 반환한다 |

## 메뉴 구성 (main.py)

```
[1] 추가  [2] 목록  [3] 월별 집계  [4] 삭제  [0] 종료
선택: 3
월 (예: 2027-01): 2027-01
수입: 3,000,000원
지출: 100,000원
잔액: 2,900,000원
- 식비: 50,000원 (50.0%)
- 교통: 35,000원 (35.0%)
- 문화: 15,000원 (15.0%)
```

| 함수 | 동작 |
|---|---|
| `add(transactions)` | 종류, 날짜, 분류, 금액, 메모를 차례로 입력받아 `service.make_transaction` 으로 객체를 만들고, 리스트에 추가한 뒤 저장한다. "추가했습니다: 거래" 를 출력한다 |
| `show_list(transactions)` | 거래를 `1. 거래` 형식으로 출력한다 |
| `show_report(transactions)` | 월을 입력받아 위 그림과 같이 출력한다. 해당하는 거래가 없으면 "해당하는 거래가 없습니다" 를 출력한다 |
| `remove(transactions)` | 목록을 출력하고 번호를 입력받아 삭제한 뒤 저장한다. "삭제했습니다: 거래" 를 출력한다 |
| `main()` | 저장된 거래를 읽고, 0을 선택할 때까지 메뉴를 반복한다. 0을 선택하면 "가계부를 종료합니다" 를 출력하고 끝낸다. 0 ~ 4 가 아니면 "0 ~ 4 중에서 입력하세요" 를 출력한다 |

- 입력 안내 문구: "종류 (1: 수입, 2: 지출): ", "날짜 (예: 2027-01-15): ", "분류 (예: 식비): ", "금액: ", "메모 (없으면 Enter): ", "월 (예: 2027-01): ", "삭제할 번호: "
- `LedgerError` 는 `main()` 의 반복문 안에서 `try` / `except ... as e` 로 한 번만 처리하고, "오류: 메시지" 를 출력한다.
- 파일의 마지막에 `if __name__ == "__main__":` 블록을 두고 `main()` 을 호출한다.

## 범위에서 제외하는 것

- 거래의 수정, 날짜순 정렬
- 여러 사용자, 비밀번호
- 웹 화면, 데이터베이스

## 구현 순서

다섯 단계로 나누어 구현합니다. 단계마다 `ledger/PROMPTS.md` 의 표준 프롬프트로 요청하고, 완료 조건을 직접 확인한 뒤 다음 단계로 넘어갑니다.

| 단계 | 내용 | 만드는 파일 |
|---|---|---|
| 1 | 거래 클래스 | models.py |
| 2 | 로직: 입력 검증과 집계 | service.py |
| 3 | 로직 테스트 | tests/test_service.py |
| 4 | 저장소: JSON 저장과 읽기 | storage.py |
| 5 | 메뉴 | main.py |

실행 명령 (저장소 루트에서 실행)

- 가계부: `python ledger/main.py`
- 테스트: `pytest ledger`
- 연습용 데이터 만들기: `python ledger/sample.py` (8건), 모두 지우기: `python ledger/sample.py reset`

### 1단계: 거래 클래스

- 파일: `ledger/models.py`
- 만들 것: `Transaction`, `Income`, `Expense` ("클래스 명세" 참고)
- `Income` 과 `Expense` 에는 `Transaction` 과 다르게 동작하는 메서드만 작성한다
- 하지 않는 것: 입력 검증, 파일 저장, 메뉴
- 완료 조건: `print(Expense("2027-01-07", "식비", 12000, "점심"))` 을 실행하면 `2027-01-07 [지출] 식비 12,000원 점심` 이 출력된다

### 2단계: 로직

- 파일: `ledger/service.py`
- 만들 것: "함수 명세 (service.py)"의 예외와 함수 전체
- 문자열을 정수로 변환하는 부분은 `try` / `except ValueError` 로 감싸고, except 블록에서 `LedgerError` 를 발생시킨다
- 월별 선택과 합계는 리스트 컴프리헨션과 `sum` 으로, 분류별 합계는 딕셔너리의 `get` 으로 작성한다
- 하지 않는 것: models.py 수정, 테스트, `input()` 과 `print()` 사용
- 완료 조건: `parse_amount("12,000")` 은 `12000` 을 반환하고, `parse_amount("만원")` 은 `LedgerError` 를 발생시킨다

### 3단계: 로직 테스트

- 파일: `ledger/tests/test_service.py`
- 테스트할 것: 금액(쉼표 제거, 숫자가 아닌 글자, 0), 날짜(공백 제거, 잘못된 형식, 잘못된 월), 거래 만들기(정상, 빈 분류, 잘못된 종류), 번호(정상, 범위 밖), 월별 선택, 합계, 잔액, 분류별 합계
- 예외는 `pytest.raises(LedgerError)` 로 확인한다
- 여러 테스트에서 사용할 거래 목록은 `make_sample()` 함수로 만든다
- 하지 않는 것: models.py, service.py 수정
- 완료 조건: 저장소 루트에서 `pytest ledger` 를 실행하면 모든 테스트가 통과한다

### 4단계: 저장소

- 파일: `ledger/storage.py`
- 만들 것: "함수 명세 (storage.py)"의 상수와 함수 전체
- 파일은 `with open(...)` 으로 열고 `encoding="utf-8"` 을 지정한다
- 파일이 없는 경우는 `try` / `except FileNotFoundError` 로 처리한다
- 하지 않는 것: models.py, service.py 수정, 메뉴
- 완료 조건: 거래를 `save` 로 저장한 뒤 `load` 로 읽으면 저장하기 전과 같은 목록이 반환된다. 확인에 사용한 파일은 삭제한다

### 5단계: 메뉴

- 파일: `ledger/main.py`
- 만들 것: "메뉴 구성"의 함수 전체
- 하지 않는 것: models.py, service.py, storage.py 수정
- 완료 조건
  - `python ledger/sample.py` 를 실행한 뒤 가계부에서 2027-01 을 집계하면 "메뉴 구성"의 그림과 같이 출력된다
  - 금액에 "만원"을 입력하면 "오류: 금액은 숫자로 입력하세요" 가 출력되고 메뉴가 다시 표시된다
  - 0 으로 종료한 뒤 다시 실행해도 거래가 남아 있다

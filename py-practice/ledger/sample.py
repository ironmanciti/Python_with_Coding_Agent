# 연습용 거래 데이터를 만드는 파일 (강사 제공 파일, 수정하지 않습니다)
# 명령은 저장소 루트(requirements.txt 가 있는 폴더)에서 실행합니다.
#
# 연습용 거래 8건 만들기: python ledger/sample.py
# 모든 거래 지우기:      python ledger/sample.py reset
#
# 실행하면 ledger/ledger.json 의 내용이 바뀝니다. 직접 입력한 거래가 있으면 사라집니다.
import json
import sys

FILE_PATH = "ledger/ledger.json"

SAMPLE = [
    {"kind": "수입", "date": "2027-01-05", "category": "급여", "amount": 3000000, "memo": "1월 급여"},
    {"kind": "지출", "date": "2027-01-07", "category": "식비", "amount": 12000, "memo": "점심"},
    {"kind": "지출", "date": "2027-01-10", "category": "교통", "amount": 35000, "memo": "교통카드 충전"},
    {"kind": "지출", "date": "2027-01-15", "category": "식비", "amount": 38000, "memo": "장보기"},
    {"kind": "지출", "date": "2027-01-20", "category": "문화", "amount": 15000, "memo": "영화"},
    {"kind": "수입", "date": "2027-02-05", "category": "급여", "amount": 3000000, "memo": "2월 급여"},
    {"kind": "지출", "date": "2027-02-08", "category": "식비", "amount": 9000, "memo": "점심"},
    {"kind": "지출", "date": "2027-02-12", "category": "통신", "amount": 45000, "memo": ""},
]

if __name__ == "__main__":
    data = [] if len(sys.argv) > 1 and sys.argv[1] == "reset" else SAMPLE
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"{FILE_PATH} 에 거래 {len(data)}건을 저장했습니다.")

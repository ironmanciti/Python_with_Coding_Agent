# 실습 9-1. pytest (수업 4)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 9-1 를 입력합니다.
# 같은 폴더의 calc.py 를 열어 add 와 divide 가 무엇을 하는지 먼저 확인합니다.
# 이 파일은 /check 가 pytest 로 실행합니다. 직접 실행하려면 터미널에서 pytest exercises/section09 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: pytest.raises를 사용하려면 가져와야 하는 모듈
# 빈칸 2: pytest가 테스트로 인식하는 함수 이름의 시작
# 빈칸 3: 식이 True인지 확인하는 키워드
# 빈칸 4: 예외가 발생하는지 확인하는 함수

import pytest                       # 빈칸 1
from calc import add, divide


def test_add() -> None:             # 빈칸 2
    assert add(1, 2) == 3            # 빈칸 3
    assert add(-1, 1) == 0


def test_divide() -> None:
    assert divide(10, 4) == 2.5


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError):  # 빈칸 4
        divide(10, 0)

""" 기대 출력
collected 3 items  <- 빈칸 1, 2
test_01_calc.py ...   [100%]  <- 빈칸 1, 3, 4
3 passed  <- 빈칸 1, 2, 3, 4
"""

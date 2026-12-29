# 실습 9-1 에서 테스트할 모듈입니다. 제공 파일이므로 수정하지 않습니다.


def add(a: int, b: int) -> int:
    return a + b


def divide(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다")
    return a / b

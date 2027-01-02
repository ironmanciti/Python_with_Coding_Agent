# 실습 9-1 에서 가져와 사용할 모듈입니다. 제공 파일이므로 수정하지 않습니다.

TAX_RATE = 0.1


def add(a: int, b: int) -> int:
    return a + b


def divide(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다")
    return a / b


def with_tax(price: int) -> int:
    return int(price * (1 + TAX_RATE))


# 이 파일을 직접 실행할 때만 아래 코드를 실행합니다
if __name__ == "__main__":
    print("calc.py 를 직접 실행했습니다")
    print(add(1, 2))

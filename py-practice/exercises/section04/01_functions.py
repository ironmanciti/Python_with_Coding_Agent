# 실습 4-1. 함수 기초 (수업 1)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 4-1 를 입력합니다.


# 1. 함수의 구조: a, b 는 매개변수, 3, 5 는 인자입니다
___ add(a, b):                # 빈칸 1: 함수를 정의하는 키워드
    result = a + b
    return result


total = ___(3, 5)             # 빈칸 2: 위에서 정의한 함수의 이름
print(total)


# 2. 반환값: return 은 값을 돌려주고, print 는 화면에 보여 주기만 합니다
def square(n):
    ___ n * n                 # 빈칸 3: 결과를 돌려주는 키워드


result = square(4)
print(result + 1)


def show_square(n):
    ___(n * n)                # 빈칸 4: 값을 화면에 출력하는 함수


result = show_square(4)
print(result)                 # 돌려준 값이 없으므로 None 입니다


# 3. 타입 힌트: multiply("3", 4) 처럼 쓰면 에디터가 오류로 표시합니다
def multiply(a: int, b: int) ___ int:  # 빈칸 5: 반환 타입 앞에 쓰는 화살표 기호
    return a * b


def greet(name: ___) -> None:  # 빈칸 6: 문자열을 받는다는 타입 힌트
    print(f"안녕하세요, {name}님")


print(multiply(3, 4))
greet("Kim")


# 4. return 과 함수 종료: 8세 미만은 0원, 65세 이상은 5000원, 나머지는 10000원
def get_fee(age: int) -> int:
    if age < 8:
        ___ 0                 # 빈칸 7: 값을 돌려주고 함수를 바로 끝내는 키워드
    if age ___ 65:            # 빈칸 8: 65세 이상인지 비교하는 연산자
        return 5000
    return 10000


print(get_fee(5))
print(get_fee(65))
print(get_fee(30))


# 5. None 을 반환하는 함수: 결과를 만들 수 없으면 None 을 돌려줍니다
def average(total: int, count: int) -> float ___ None:  # 빈칸 9: "float 또는 None"을 나타내는 기호
    if ___:                   # 빈칸 10: 0으로 나누게 되는지 확인하는 조건
        return ___            # 빈칸 11: 결과가 없음을 나타내는 값
    return total / count


print(average(170, 2))

result = average(100, 0)
if result ___ None:           # 빈칸 12: None인지 확인할 때 쓰는 연산자
    print("계산할 수 없습니다")
else:
    print(result)

""" 기대 출력
8  <- 빈칸 1, 2
17  <- 빈칸 3
16  <- 빈칸 4
None
12  <- 빈칸 5
안녕하세요, Kim님  <- 빈칸 6
0  <- 빈칸 7
5000  <- 빈칸 8
10000
85.0  <- 빈칸 9
계산할 수 없습니다  <- 빈칸 10, 11, 12
"""

# 실습 8-1. 예외 처리와 파일 입출력 (수업 1)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 8-1 를 입력합니다.


# 1. 예외: 실행 중에 오류가 발생하면 프로그램이 그 지점에서 멈춥니다
# 오류마다 이름이 있으며, except 에 그 이름을 적어 처리합니다
user = {"name": "Kim"}
nums = [1, 2, 3]

try:
    print(5 + "5")
except TypeError:             # 빈칸 1: 타입이 맞지 않을 때 발생하는 예외
    print("타입이 맞지 않습니다")

try:
    print(user["email"])
except KeyError:              # 빈칸 2: 딕셔너리에 없는 키를 조회할 때 발생하는 예외
    print("없는 키입니다")

try:
    print(nums[10])
except IndexError:            # 빈칸 3: 범위를 벗어난 인덱스를 사용할 때 발생하는 예외
    print("범위를 벗어난 인덱스입니다")


# 2. try / except: 오류가 발생할 수 있는 코드를 try 에 둡니다
def print_next_age(text: str) -> None:
    try:                      # 빈칸 4: 오류가 발생할 수 있는 코드를 시작하는 키워드
        age = int(text)
        print(f"내년에는 {age + 1}살입니다")
    except ValueError:        # 빈칸 5: int("스물") 처럼 값이 적절하지 않을 때 발생하는 예외
        print("숫자를 입력해야 합니다")


print_next_age("20")
print_next_age("스물")
print("프로그램 계속 실행")


# 3. else 와 finally: 결과에 따라 실행할 코드를 구분합니다
def divide(a: int, b: int) -> None:
    try:
        result = a / b
    except ZeroDivisionError as e:  # 빈칸 6: 오류 내용을 변수 e 에 담는 키워드
        print(f"오류: {e}")
    else:                     # 빈칸 7: 예외가 발생하지 않았을 때 실행하는 블록
        print(f"결과: {result}")
    finally:                  # 빈칸 8: 예외와 관계없이 항상 마지막에 실행하는 블록
        print("계산 종료")


divide(10, 2)
divide(10, 0)


# 4. raise: 잘못된 상황을 발견하면 직접 예외를 발생시킵니다
def withdraw(balance: int, amount: int) -> int:
    if amount <= 0:
        raise ValueError("출금액은 0보다 커야 합니다")  # 빈칸 9: 예외를 발생시키는 키워드
    return balance - amount


try:
    print(withdraw(1000, 300))
    print(withdraw(1000, -500))
except ValueError as e:
    print(f"출금 실패: {e}")


# 5. 사용자 정의 예외: 필요하면 예외 클래스를 직접 만듭니다
class InsufficientBalanceError(Exception):  # 빈칸 10: 예외 클래스를 만들 때 상속하는 클래스
    pass                      # 아무것도 하지 않는 문장입니다


def withdraw_checked(balance: int, amount: int) -> int:
    if amount > balance:
        raise InsufficientBalanceError(f"잔액 부족: {balance} < {amount}")
    return balance - amount


try:
    withdraw_checked(1000, 5000)
except InsufficientBalanceError as e:  # 빈칸 11: 위에서 만든 예외 클래스의 이름
    print(e)


# 6. 파일 쓰기: with 문을 사용하면 블록이 끝날 때 파일을 자동으로 닫습니다
# 한글이 포함된 파일에는 encoding="utf-8" 을 지정합니다
with open("memo.txt", "w", encoding="utf-8") as f:
    f.write("예전 메모\n")

with open("memo.txt", "w", encoding="utf-8") as f:  # 빈칸 12: 기존 내용을 지우고 쓰는 모드 (따옴표 포함)
    f.write("첫 번째 줄\n")

with open("memo.txt", "a", encoding="utf-8") as f:  # 빈칸 13: 기존 내용 뒤에 추가하는 모드 (따옴표 포함)
    f.write("두 번째 줄\n")


# 7. 파일 읽기: 모드를 생략하면 읽기("r")이며, 파일이 없으면 FileNotFoundError 가 발생합니다
with open("memo.txt", encoding="utf-8") as f:
    content = f.read()        # 빈칸 14: 파일 전체를 문자열 하나로 읽는 메서드
print(content.split("\n"))    # \n 은 줄바꿈 문자입니다

with open("memo.txt", encoding="utf-8") as f:
    for line in f:            # 한 줄씩 읽습니다
        print(f"[{line.strip()}]")  # 빈칸 15: 줄 끝의 줄바꿈 문자를 제거하는 메서드

""" 기대 출력
타입이 맞지 않습니다  <- 빈칸 1
없는 키입니다  <- 빈칸 2
범위를 벗어난 인덱스입니다  <- 빈칸 3
내년에는 21살입니다  <- 빈칸 4
숫자를 입력해야 합니다  <- 빈칸 4, 5
프로그램 계속 실행
결과: 5.0  <- 빈칸 7
계산 종료  <- 빈칸 8
오류: division by zero  <- 빈칸 6
계산 종료  <- 빈칸 8
700
출금 실패: 출금액은 0보다 커야 합니다  <- 빈칸 9
잔액 부족: 1000 < 5000  <- 빈칸 10, 11
['첫 번째 줄', '두 번째 줄', '']  <- 빈칸 12, 13, 14
[첫 번째 줄]  <- 빈칸 12, 13, 15
[두 번째 줄]  <- 빈칸 13, 15
"""

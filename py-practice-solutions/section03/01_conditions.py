# 실습 3-1. 조건문 (수업 1)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 3-1 를 입력합니다.

# 1. 비교 연산자
a = 5
print(a == 5)                 # 빈칸 1: 두 값이 같은지 비교하는 연산자 (= 는 할당입니다)
print(a != 8)                 # 빈칸 2: 두 값이 다른지 비교하는 연산자
print(a >= 5)                 # 빈칸 3: 크거나 같은지 비교하는 연산자
print(a <= 4)
print(0 <= a < 10)            # 빈칸 4: a가 0 이상 10 미만인지 확인하는 범위 비교

# 2. if / elif / else
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:             # 빈칸 5: 앞의 조건이 거짓일 때 다음 조건을 확인하는 키워드
    grade = "C"
else:
    grade = "F"
print(grade)

temperature = 15
if temperature >= 30:
    print("더움")
else:                         # 빈칸 6: 모든 조건이 거짓일 때 실행하는 키워드
    print("덥지 않음")

teacher = None
if teacher is None:           # None과 비교할 때는 is None 을 사용합니다
    print("선생님 미정")

# 3. Truthy와 Falsy
print(bool(" "))              # 공백 문자도 문자이므로 True 입니다
print(bool(0))                # 빈칸 7: 조건에서 거짓으로 취급하는 숫자

name = ""
if name:                      # 빈칸 8: 이름을 담은 변수. 빈 문자열은 Falsy 입니다
    print(f"{name}님 환영합니다")
else:
    print("이름을 입력하세요")

# 4. 논리 연산자
age = 25
has_ticket = False
if age >= 19 and has_ticket:  # 빈칸 9: 양쪽이 모두 참일 때 참
    print("입장 가능")
else:
    print("입장 불가")

if not (age < 19 or has_ticket is False):  # 위와 같은 조건을 not으로 표현
    print("같은 조건: 입장 가능")
else:
    print("같은 조건: 입장 불가")

is_admin = False
is_owner = True
if is_admin or is_owner:      # 빈칸 10: 한쪽이라도 참이면 참
    print("수정 가능")
else:
    print("수정 불가")

is_closed = False
if not is_closed:             # 빈칸 11: 참과 거짓을 뒤집는 연산자
    print("영업 중")
else:
    print("영업 종료")

""" 기대 출력
True  <- 빈칸 1
True  <- 빈칸 2
True  <- 빈칸 3
False
True  <- 빈칸 4
B  <- 빈칸 5
덥지 않음  <- 빈칸 6
선생님 미정
True
False  <- 빈칸 7
이름을 입력하세요  <- 빈칸 8
입장 불가  <- 빈칸 9
같은 조건: 입장 불가
수정 가능  <- 빈칸 10
영업 중  <- 빈칸 11
"""

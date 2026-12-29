# 실습 2-1. 변수, 자료형, 연산자 (수업 1 ~ 3)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 2-1 를 입력합니다.

# 1. 변수와 이름 짓기
MAX_COUNT = 30                # 상수는 대문자로 씁니다
student_count = 10            # 빈칸 1: 학생 수를 담을 변수 이름. student 와 count 를 밑줄(_)로 잇습니다
print(student_count, MAX_COUNT)

x, y = 7, 2                   # 빈칸 2: 2를 할당할 변수 이름
print(x, y)

value = 10
print(type(value))
value = "열"                   # 빈칸 3: 따옴표로 감싼 값 (내용은 자유)
print(type(value))

# 2. 기본 자료형과 None
average = 85.5
print(type(average))          # 빈칸 4: 소수점이 있는 값을 할당한 변수

is_open = True                # 빈칸 5: 참 또는 거짓을 나타내는 값. 첫 글자는 대문자입니다
print(type(is_open))

teacher = None                # 빈칸 6: 아직 정해지지 않은 값
print(teacher)
print(teacher is None)        # 빈칸 7: None인지 확인할 때 쓰는 연산자

# 3. 산술 연산자 (x = 7, y = 2)
print(x / y)
print(x // y)                 # 빈칸 8: 나눗셈의 몫을 구하는 연산자
print(x % y)                  # 빈칸 9: 나눗셈의 나머지를 구하는 연산자
print(x ** y)

# 4. 형 변환
price = "12000"
print(int(price) + 1000)      # 빈칸 10: 문자열을 정수로 변환하는 함수
print(float("3.5") + 1)
print(str(10) + "5")

# 5. 복합 대입 연산자
total: int = 3000             # 타입 힌트
total += 5000                 # 빈칸 11: 현재 값에 더하고 다시 할당하는 연산자
total -= 1000
print(total)

""" 기대 출력
10 30  <- 빈칸 1
7 2  <- 빈칸 2
<class 'int'>
<class 'str'>  <- 빈칸 3
<class 'float'>  <- 빈칸 4
<class 'bool'>  <- 빈칸 5
None  <- 빈칸 6
True  <- 빈칸 6, 7
3.5
3  <- 빈칸 8
1  <- 빈칸 9
49
13000  <- 빈칸 10
4.5
105
7000  <- 빈칸 11
"""

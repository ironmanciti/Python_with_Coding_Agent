# 실습 2-2. 문자열과 입출력 (수업 4 ~ 5)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 2-2 를 입력합니다.

# 1. f-string
name = "Kim"
price = 12500
pi = 3.14159
print(f"{name}님, 결제 금액은 {price}원입니다")  # 빈칸 1: 이름을 담은 변수
print(f"부가세: {price * 0.1}원")
print(f"{price:,}원")          # 빈칸 2: 천 단위 쉼표를 넣는 서식
print(f"{pi:.2f}")            # 빈칸 3: 소수점 둘째 자리까지 나타내는 서식
print(f"[{price:>8}]")        # 8칸 오른쪽 정렬

# 2. 인덱싱과 슬라이싱
text = "Python"
print(text[0])                # 빈칸 4: 첫 번째 문자의 인덱스
print(text[-1])               # 빈칸 5: 마지막 문자의 음수 인덱스
print(text[0:2])
print(text[:3])               # 빈칸 6: 처음부터 세 글자를 자르는 슬라이싱
print(text[2:])

# 3. 문자열 메서드
message = "  Hello, Python  "
clean = message.strip()       # 빈칸 7: 앞뒤 공백을 제거하는 메서드
print(clean)
print(clean.upper())          # 빈칸 8: 대문자로 변환하는 메서드
print(clean.replace("Hello", "Hi"))
print("a,b,c".split(","))     # 빈칸 9: 구분자로 나누어 리스트로 만드는 메서드
print("-".join(["a", "b"]))   # 빈칸 10: 리스트를 하나의 문자열로 만드는 메서드
print("Py" in clean)          # 빈칸 11: 문자열에 들어 있는지 확인하는 연산자
print(len(clean))             # 빈칸 12: 문자열의 길이를 구하는 함수

# 4. 입력과 출력
# 키보드로 입력받을 때는 age_text = input("나이: ") 로 씁니다.
# 채점할 때는 입력할 수 없으므로 값을 직접 할당합니다.
age_text = "20"               # input()의 결과는 항상 문자열입니다
age = int(age_text)
print(f"{name}님은 내년에 {age + 1}살입니다")
print("2026", "12", "25", sep="/")  # 빈칸 13: 값 사이의 구분 문자를 정하는 인자
print("Hello, ", end="")      # 빈칸 14: 출력의 끝 문자를 정하는 인자
print("Python")

""" 기대 출력
Kim님, 결제 금액은 12500원입니다  <- 빈칸 1
부가세: 1250.0원
12,500원  <- 빈칸 2
3.14  <- 빈칸 3
[   12500]
P  <- 빈칸 4
n  <- 빈칸 5
Py
Pyt  <- 빈칸 6
thon
Hello, Python  <- 빈칸 7
HELLO, PYTHON  <- 빈칸 8
Hi, Python
['a', 'b', 'c']  <- 빈칸 9
a-b  <- 빈칸 10
True  <- 빈칸 11
13  <- 빈칸 12
Kim님은 내년에 21살입니다
2026/12/25  <- 빈칸 13
Hello, Python  <- 빈칸 14
"""

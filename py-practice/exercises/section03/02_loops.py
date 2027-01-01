# 실습 3-2. 반복문 (수업 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 3-2 를 입력합니다.
# print(값, end=" ") 은 줄을 바꾸지 않고 한 칸 띄워 이어서 출력합니다.

# 1. while 문
count = 3
___ count > 0:                # 빈칸 1: 조건이 참인 동안 블록을 반복하는 키워드
    print(count, end=" ")
    count -= 1                # 이 줄이 없으면 반복이 끝나지 않습니다 (멈추려면 Ctrl + C)
print("발사!")

# 2. break 와 continue
n = 0
while n < 10:
    n += 1
    if n == 4:
        ___                   # 빈칸 2: 반복을 바로 끝내는 키워드
    print(n, end=" ")
print("종료")

n = 0
while n < 5:
    n += 1
    if n % 2 == 0:
        ___                   # 빈칸 3: 남은 코드를 건너뛰고 다음 반복으로 넘어가는 키워드
    print(n, end=" ")
print("홀수만 출력")

number = 1
while True:                   # 몇 번 반복할지 미리 알 수 없을 때 사용합니다
    if number * number > 50:
        break
    number += 1
print(number)

# 3. for 문과 range()
___ i in range(5):            # 빈칸 4: 값을 하나씩 꺼내며 반복하는 키워드
    print(i, end=" ")
print()

for i in range(___):          # 빈칸 5: 1부터 5까지 만드는 시작 값과 끝 값 (끝 값은 포함하지 않습니다)
    print(i, end=" ")
print()

for i in range(0, 10, ___):   # 빈칸 6: 0, 2, 4, 6, 8 을 만드는 간격
    print(i, end=" ")
print()

for i in range(5, 0, ___):    # 빈칸 7: 5부터 1까지 거꾸로 만드는 간격
    print(i, end=" ")
print()

for ch ___ "abc":             # 빈칸 8: 꺼낼 대상 앞에 쓰는 키워드
    print(ch, end=" ")
print()

# 4. for 문과 while 문 (1부터 100까지 합계)
total = 0
for i in range(1, ___):       # 빈칸 9: 100까지 더하기 위한 끝 값
    total += i
print(total)

total = 0
i = 1
while i <= 100:
    total += i
    i += 1
print(total)

# 5. 조건 표현식
score = 85
result = "합격" ___ score >= 60 else "불합격"  # 빈칸 10: 조건 앞에 쓰는 키워드
print(result)

number = 7
kind = "짝수" if number % 2 == 0 ___ "홀수"  # 빈칸 11: 조건이 거짓일 때의 값 앞에 쓰는 키워드
print(kind)

""" 기대 출력
3 2 1 발사!  <- 빈칸 1
1 2 3 종료  <- 빈칸 2
1 3 5 홀수만 출력  <- 빈칸 3
8
0 1 2 3 4  <- 빈칸 4
1 2 3 4 5  <- 빈칸 5
0 2 4 6 8  <- 빈칸 6
5 4 3 2 1  <- 빈칸 7
a b c  <- 빈칸 8
5050  <- 빈칸 9
5050
합격  <- 빈칸 10
홀수  <- 빈칸 11
"""

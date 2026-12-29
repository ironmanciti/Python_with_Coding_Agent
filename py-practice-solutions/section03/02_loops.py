# 실습 3-2. 반복문 (수업 3 ~ 4)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 3-2 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 1부터 10까지의 정수를 만드는 함수
# 빈칸 2: 남은 코드를 건너뛰고 다음 반복으로
# 빈칸 3: 현재 값에서 1을 빼고 다시 할당
# 빈칸 4: 값1 ___ 조건 else 값2

total = 0
for i in range(1, 11):            # 빈칸 1
    if i % 2 == 0:
        continue                    # 빈칸 2
    total += i
print(total)

count = 3
while count > 0:
    print(count)
    count -= 1                # 빈칸 3

label = "홀수" if total % 2 == 1 else "짝수"   # 빈칸 4
print(label)

""" 기대 출력
25  <- 빈칸 1, 2
3  <- 빈칸 3
2  <- 빈칸 3
1  <- 빈칸 3
홀수  <- 빈칸 4
"""

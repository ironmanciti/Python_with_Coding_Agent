# 실습 6-2. 순회와 컴프리헨션 (수업 3 ~ 4)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 6-2 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: (번호, 요소)를 돌려주는 함수
# 빈칸 2: 같은 위치의 요소를 묶는 함수
# 빈칸 3: 컴프리헨션에서 반복을 나타내는 키워드
# 빈칸 4: 조건이 참인 요소만 남기는 키워드

names = ["Kim", "Lee", "Park"]
scores = [90, 75, 82]

for i, name in enumerate(names, start=1):       # 빈칸 1
    print(i, name)

for name, score in zip(names, scores):    # 빈칸 2
    if score >= 80:
        print(name, score)

squares = [n ** 2 for n in range(1, 4)]   # 빈칸 3
passed = [s for s in scores if s >= 80]  # 빈칸 4
print(squares, passed)

""" 기대 출력
1 Kim  <- 빈칸 1
2 Lee  <- 빈칸 1
3 Park  <- 빈칸 1
Kim 90  <- 빈칸 2
Park 82  <- 빈칸 2
[1, 4, 9] [90, 82]  <- 빈칸 3, 4
"""

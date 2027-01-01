# 실습 6-2. 순회, 컴프리헨션, 내장 함수 (수업 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 6-2 를 입력합니다.

names = ["Kim", "Lee", "Park"]
scores = [90, 75, 82]

# 1. enumerate: 번호와 요소를 함께 꺼냅니다. range(len(names)) 보다 짧고 분명합니다
for i, name in enumerate(names):  # 빈칸 1: (번호, 요소)를 돌려주는 함수
    print(i, name)            # 번호는 0부터 시작합니다

for i, name in enumerate(names, start=1):  # 빈칸 2: 번호를 1부터 시작하게 하는 값
    print(i, name)

# 2. zip: 두 리스트에서 같은 위치의 요소를 함께 꺼냅니다
for name, score in zip(names, scores):  # 빈칸 3: 같은 위치의 요소를 묶는 함수
    print(f"{name}: {score}점")

# 3. 리스트 컴프리헨션: for 문으로 새 리스트를 만드는 코드를 한 줄로 씁니다
squares = []
for n in range(1, 6):
    squares.append(n ** 2)
print(squares)

squares = [n ** 2 for n in range(1, 6)]  # 빈칸 4: 위의 for 문에서 append 한 식
print(squares)

doubles = [n * 2 for n in range(1, 4)]  # 빈칸 5: 반복을 나타내는 키워드
print(doubles)

# 4. 조건이 있는 컴프리헨션: 조건이 참인 요소만 남깁니다
evens = []
for n in range(10):
    if n % 2 == 0:
        evens.append(n)
print(evens)

evens = [n for n in range(10) if n % 2 == 0]  # 빈칸 6: 위의 if 문에 쓴 조건
print(evens)

passed = [s for s in scores if s >= 80]  # 빈칸 7: 조건을 나타내는 키워드
print(passed)

# 5. 리스트에 사용하는 내장 함수: 개수, 합계, 최댓값, 최솟값을 구합니다
scores = [82, 95, 70]
print(len(scores))            # 빈칸 8: 요소의 개수를 구하는 함수
print(sum(scores))            # 빈칸 9: 합계를 구하는 함수
print(max(scores))            # 빈칸 10: 최댓값을 구하는 함수
print(min(scores))            # 빈칸 11: 최솟값을 구하는 함수
print(round(sum(scores) / len(scores), 1))  # 빈칸 12: 평균을 소수점 첫째 자리까지 반올림하는 함수
# 빈 리스트에 max() 를 사용하면 ValueError 가 발생합니다: max([])
print(max([], default=0))     # 빈칸 13: 빈 리스트일 때의 값을 지정하는 인자 이름

# 6. sorted 와 sort 의 차이: sorted 는 새 리스트를 돌려주고, sort 는 리스트 자체를 정렬합니다
print(sorted(scores))         # 빈칸 14: 정렬한 새 리스트를 돌려주는 함수
print(sorted(scores, reverse=True))  # 빈칸 15: 내림차순으로 정렬하게 하는 값
print(scores)                 # sorted 를 사용해도 원래 리스트는 그대로입니다
scores.sort()
print(scores)                 # sort 를 사용하면 원래 리스트가 바뀝니다

""" 기대 출력
0 Kim  <- 빈칸 1
1 Lee  <- 빈칸 1
2 Park  <- 빈칸 1
1 Kim  <- 빈칸 2
2 Lee  <- 빈칸 2
3 Park  <- 빈칸 2
Kim: 90점  <- 빈칸 3
Lee: 75점  <- 빈칸 3
Park: 82점  <- 빈칸 3
[1, 4, 9, 16, 25]
[1, 4, 9, 16, 25]  <- 빈칸 4
[2, 4, 6]  <- 빈칸 5
[0, 2, 4, 6, 8]
[0, 2, 4, 6, 8]  <- 빈칸 6
[90, 82]  <- 빈칸 7
3  <- 빈칸 8
247  <- 빈칸 9
95  <- 빈칸 10
70  <- 빈칸 11
82.3  <- 빈칸 12
0  <- 빈칸 13
[70, 82, 95]  <- 빈칸 14
[95, 82, 70]  <- 빈칸 15
[82, 95, 70]
[70, 82, 95]
"""

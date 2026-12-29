# 실습 6-1. 리스트와 튜플 (수업 1 ~ 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 6-1 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 리스트의 끝에 추가하는 메서드
# 빈칸 2: 마지막 요소를 꺼내 돌려주는 메서드
# 빈칸 3: 두 번째 요소부터 끝까지
# 빈칸 4: 아래 줄에서 사용하는 변수 이름

fruits = ["apple", "banana"]
fruits.___("cherry")          # 빈칸 1
fruits.insert(0, "kiwi")
removed = fruits.___()        # 빈칸 2
print(fruits, removed)
print(fruits[___])            # 빈칸 3

point = (3, 5)
x, ___ = point                # 빈칸 4
print(x + y)

""" 기대 출력
['kiwi', 'apple', 'banana'] cherry  <- 빈칸 1, 2
['apple', 'banana']  <- 빈칸 3
8  <- 빈칸 4
"""

# 실습 5-1. 딕셔너리 기초 (수업 1)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 5-1 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 20을 21로 바꿀 키 (문자열)
# 빈칸 2: 키와 값을 삭제하는 키워드
# 빈칸 3: 딕셔너리에 키가 있는지 확인하는 연산자

user = {"name": "Kim", "age": 20}
user["email"] = "kim@example.com"

user["age"] = 21                   # 빈칸 1
del user["email"]                # 빈칸 2

print(user)
print(len(user), "name" in user)   # 빈칸 3

""" 기대 출력
{'name': 'Kim', 'age': 21}  <- 빈칸 1, 2
2 True  <- 빈칸 2, 3
"""

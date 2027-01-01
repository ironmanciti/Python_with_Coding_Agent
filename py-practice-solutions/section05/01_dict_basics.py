# 실습 5-1. 딕셔너리와 키 추가, 수정, 삭제 (수업 1)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 5-1 를 입력합니다.

# 1. 생성과 조회: 키로 값을 찾습니다. 값은 어떤 타입이든 저장할 수 있습니다
user = {
    "name": "Kim",            # 빈칸 1: 키와 값 사이에 쓰는 기호
    "age": 20,
    "is_member": True,
}
print(user["name"])
print(user["age"])            # 빈칸 2: 나이를 조회할 키 (문자열)
print(user["is_member"])
print(len(user))              # 빈칸 3: 키와 값의 쌍이 몇 개인지 세는 함수
# 없는 키를 조회하면 KeyError 가 발생합니다: user["email"]

# 2. 키 추가와 수정: 키가 없으면 추가되고, 있으면 값이 수정됩니다
user = {"name": "Kim", "age": 20}
user["email"] = "kim@example.com"  # 빈칸 4: 이메일을 저장할 새 키 (문자열)
print(user["email"])
print(len(user))

user["age"] = 21              # 빈칸 5: 값을 새로 할당하는 기호
print(user["age"])
print(len(user))              # 키는 중복되지 않으므로 개수가 그대로입니다

# 3. 키 삭제: del 은 삭제만 하고, pop 은 삭제한 값을 돌려줍니다
del user["email"]             # 빈칸 6: 키와 값을 삭제하는 키워드
print(user)

age = user.pop("age")         # 빈칸 7: 키를 삭제하고 그 값을 돌려주는 메서드
print(age)
print(user)

# 4. 키 확인: 없는 키를 조회하거나 삭제하면 KeyError 이므로 먼저 확인합니다
print("name" in user)         # 빈칸 8: 키가 있는지 확인하는 연산자
print("Kim" in user)          # 값이 아니라 키를 확인하므로 False 입니다

if "email" not in user:       # 빈칸 9: 키가 없는지 확인하는 연산자 (두 단어)
    print("이메일이 없습니다")


# 5. 타입 힌트: 키는 문자열, 값은 정수인 딕셔너리를 받습니다
def get_score(scores: dict[str, int], name: str) -> int:  # 빈칸 10: 딕셔너리 타입의 이름
    return scores[name]       # 빈칸 11: 키가 들어 있는 매개변수 (따옴표 없이)


print(get_score({"Kim": 90, "Lee": 85}, "Lee"))

""" 기대 출력
Kim  <- 빈칸 1
20  <- 빈칸 2
True
3  <- 빈칸 3
kim@example.com  <- 빈칸 4
3  <- 빈칸 4
21  <- 빈칸 5
3
{'name': 'Kim', 'age': 21}  <- 빈칸 6
21  <- 빈칸 7
{'name': 'Kim'}  <- 빈칸 7
True  <- 빈칸 8
False
이메일이 없습니다  <- 빈칸 9
85  <- 빈칸 10, 11
"""

# 실습 6-1. 리스트와 튜플 (수업 1)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 6-1 를 입력합니다.

# 1. 리스트: 여러 값을 순서대로 저장하고, 인덱스로 조회하거나 변경합니다
fruits = ["apple", "banana", "cherry"]
print(fruits[0])
print(fruits[-1])             # 빈칸 1: 마지막 요소를 가리키는 음수 인덱스
# 범위를 벗어난 인덱스를 조회하면 IndexError 가 발생합니다: fruits[3]

fruits[1] = "kiwi"            # 요소 변경
print(fruits)
print("kiwi" in fruits)

# 2. 리스트 메서드: 요소를 추가, 삭제, 정렬합니다
nums = [2, 1, 3]
nums.append(5)                # 빈칸 2: 끝에 추가하는 메서드
print(nums)
nums.insert(0, 9)             # 빈칸 3: 맨 앞에 추가할 때의 위치 (인덱스)
print(nums)
nums.remove(1)                # 빈칸 4: 값이 1인 요소를 찾아 삭제하는 메서드
print(nums)
last = nums.pop()             # 빈칸 5: 마지막 요소를 꺼내 돌려주는 메서드
print(last, nums)
nums.sort()                   # 빈칸 6: 오름차순으로 정렬하는 메서드
print(nums)
result = nums.sort(reverse=True)  # 내림차순으로 정렬합니다
print(nums, result)           # sort 는 리스트를 직접 바꾸고 None 을 돌려줍니다

# 3. 참조와 복사: 할당은 복사가 아니므로 a 와 b 는 같은 리스트입니다
a = [1, 2, 3]
b = a
b.append(4)
print(a)                      # b 에 추가했지만 a 도 바뀝니다
print(a is b)

c = a.copy()                  # 빈칸 7: 같은 내용의 새 리스트를 만드는 메서드
print(a is c)                 # 빈칸 8: 내용이 아니라 같은 리스트인지 확인하는 연산자
c.append(5)
print(a)                      # 복사한 c 에 추가했으므로 a 는 그대로입니다


# 4. 기본값 인자와 리스트: 기본값을 [] 로 두면 호출할 때마다 같은 리스트를 사용합니다
def add_item(item: str, items: list[str] | None = None) -> list[str]:  # 빈칸 9: 리스트 대신 기본값으로 두는 값
    if items is None:
        items = []            # 빈칸 10: 호출할 때마다 새로 만드는 빈 리스트
    items.append(item)
    return items


print(add_item("a"))
print(add_item("b"))

# 5. 튜플과 언패킹: 튜플은 만든 뒤에 요소를 바꿀 수 없습니다
point = (3, 5)
print(point[0])               # point[0] = 10 처럼 바꾸면 TypeError 가 발생합니다
x, y = point                  # 언패킹: 요소를 변수에 하나씩 나누어 할당합니다
print(x, y)
x, y = y, x                   # 빈칸 11: 두 변수의 값을 서로 바꾸도록 적는 순서
print(x, y)


def first_last(values: list[int]) -> tuple[int, int]:
    return values[0], values[-1]  # 빈칸 12: 함께 돌려줄 values 의 마지막 요소


first, last = first_last([4, 1, 7])
print(first, last)

# 6. 리스트 슬라이싱: [a:b] 는 a 부터 b 앞까지이며, 원래 리스트는 바뀌지 않습니다
nums = [10, 20, 30, 40, 50]
print(nums[1:3])              # 빈칸 13: 인덱스 1부터 3 앞까지
print(nums[:2])
print(nums[2:])
print(nums[-2:])              # 빈칸 14: 뒤에서 2개 (음수 인덱스 사용)
print(nums[::2])              # 빈칸 15: 2칸 간격
print(nums[::-1])             # 빈칸 16: 순서를 뒤집는 슬라이싱
print(nums)

""" 기대 출력
apple
cherry  <- 빈칸 1
['apple', 'kiwi', 'cherry']
True
[2, 1, 3, 5]  <- 빈칸 2
[9, 2, 1, 3, 5]  <- 빈칸 3
[9, 2, 3, 5]  <- 빈칸 4
5 [9, 2, 3]  <- 빈칸 5
[2, 3, 9]  <- 빈칸 6
[9, 3, 2] None
[1, 2, 3, 4]
True
False  <- 빈칸 7, 8
[1, 2, 3, 4]  <- 빈칸 7
['a']  <- 빈칸 9, 10
['b']  <- 빈칸 9, 10
3
3 5
5 3  <- 빈칸 11
4 7  <- 빈칸 12
[20, 30]  <- 빈칸 13
[10, 20]
[30, 40, 50]
[40, 50]  <- 빈칸 14
[10, 30, 50]  <- 빈칸 15
[50, 40, 30, 20, 10]  <- 빈칸 16
[10, 20, 30, 40, 50]
"""

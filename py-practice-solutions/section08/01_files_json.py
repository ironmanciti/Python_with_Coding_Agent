# 실습 8-1. 파일과 JSON (수업 1 ~ 4)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 8-1 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 블록이 끝나면 파일을 닫는 문장
# 빈칸 2: Python 값을 파일에 JSON으로 저장
# 빈칸 3: 파일의 JSON을 Python 값으로 읽기
# 빈칸 4: 없는 파일을 열 때 발생하는 예외

import json

todos = [{"title": "우유 사기", "completed": False}, {"title": "운동", "completed": True}]

with open("todos.json", "w", encoding="utf-8") as f:   # 빈칸 1
    json.dump(todos, f, ensure_ascii=False)            # 빈칸 2

with open("todos.json", encoding="utf-8") as f:
    loaded = json.load(f)                              # 빈칸 3

for todo in loaded:
    mark = "완료" if todo["completed"] else "진행 중"
    print(f"{todo['title']}: {mark}")

try:
    with open("none.json", encoding="utf-8") as f:
        f.read()
except FileNotFoundError:                                           # 빈칸 4
    print("파일이 없습니다")

""" 기대 출력
우유 사기: 진행 중  <- 빈칸 1, 2, 3
운동: 완료  <- 빈칸 1, 2, 3
파일이 없습니다  <- 빈칸 4
"""

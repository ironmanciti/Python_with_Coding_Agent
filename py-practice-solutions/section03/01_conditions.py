# 실습 3-1. 조건문 (수업 1 ~ 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 3-1 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: if 다음에 오는 두 번째 조건의 키워드
# 빈칸 2: 두 조건이 모두 참이어야 참
# 빈칸 3: 빈 문자열은 Falsy입니다. 거짓을 참으로 뒤집는 연산자

score = 85
attendance = 0.9

if score >= 90:
    grade = "A"
elif score >= 80:                  # 빈칸 1
    grade = "B"
else:
    grade = "C"

passed = score >= 60 and attendance >= 0.8   # 빈칸 2
print(grade, passed)

name = ""
if not name:                      # 빈칸 3
    print("이름이 없습니다")

""" 기대 출력
B True  <- 빈칸 1, 2
이름이 없습니다  <- 빈칸 3
"""

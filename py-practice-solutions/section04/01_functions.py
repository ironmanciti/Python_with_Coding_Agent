# 실습 4-1. 함수 기초 (수업 1 ~ 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 4-1 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 값을 돌려주고 함수를 끝내는 키워드
# 빈칸 2: / 연산의 결과 타입
# 빈칸 3: 0으로 나누는 경우를 먼저 확인하는 조건

def get_result(score: int) -> str:
    if score < 0 or score > 100:
        return "잘못된 점수"          # 빈칸 1
    if score >= 80:
        return "합격"
    return "불합격"


def average(a: int, b: int) -> float:   # 빈칸 2
    return (a + b) / 2


def safe_divide(a: int, b: int) -> float | None:
    if b == 0:                        # 빈칸 3
        return None
    return a / b


print(get_result(120))
print(get_result(85))
print(average(80, 95))
print(safe_divide(10, 0))

""" 기대 출력
잘못된 점수  <- 빈칸 1
합격  <- 빈칸 1
87.5  <- 빈칸 2
None  <- 빈칸 3
"""

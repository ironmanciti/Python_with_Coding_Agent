# 실습 2-1. 자료형 확인 (수업 1 ~ 2)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 2-1 를 입력합니다.
#
# 빈칸 힌트
# 빈칸 1: 아직 정해지지 않은 값
# 빈칸 2: 소수점이 있는 값을 할당한 변수
# 빈칸 3: None인지 확인할 때 쓰는 연산자

course_name = "Python"
student_count = 10
average = 85.5
is_open = True
teacher = None                 # 빈칸 1

print(type(course_name))
print(type(average))              # 빈칸 2
print(type(is_open))
print(teacher is None)       # 빈칸 3

""" 기대 출력
<class 'str'>
<class 'float'>  <- 빈칸 2
<class 'bool'>
True  <- 빈칸 1, 3
"""

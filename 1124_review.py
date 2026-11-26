# # 1) 출력
# print(" 안녕하세여")

# # 2) 변수와 자료형
# name = "홍길동" # 문자열 str -> 같다라는 뜻이 아니라, 왼쪽(바구니)에 있는 변수에 오른쪽에 있는 것을 집어 넛는 것
# age = 17 # 정수 int
# height = 168.5 # 실수 float
# is_student = True # 참/거짓 bool

# def add(num1, num2, giho):
#     if giho == '+':
#         num1 + num2
#     elif giho == '-':
#         num1 - num2

#     return
# add(1,2,'+')

# 삼각형 만들기
"""
나의 풀이
for i in range(1, 6):  # i ; 변수
    print("*" * i)

for i in range(1, 6):
    print(" " * i + "*" * (6 - i))
"""

n = 5
for i in range(n, 0, -1):
    print("*" * i)
# range(끝)
# range(시작, 끝) <- 끝 값 포함 안함
# range(시작, 끝, 간격)

for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)

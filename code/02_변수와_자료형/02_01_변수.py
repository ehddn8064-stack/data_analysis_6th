# temp 변수에 숫자 25 할당
temp = 25
print("25 할당 :", temp)  # 25

# temp 변수에 문자열 "temp" 재할당
temp = "temp"
print("temp 글자 출력 :", temp)  # temp

# temp 변수에 숫자 30 재할당
temp = 30
print("30 할당 :", temp)  # 30

# temp 변수에 숫자 35 재할당
temp = temp + 10
print("더해서 할당 :", temp)  # 35

# 변수 이름 규칙 (영문자, 숫자, 언더바(_)만 사용)
#! 숫자로 시작 금지
# 2temp = 10

#! 중간 공백 불가
# te mp = 10

#! 예약어 변수명으로 사용 불가
# if, for, while, def, class, import, from, as, with, try, except,
# finally, raise, return, yield, lambda, global, nonlocal, assert,
# del, pass, break, continue, and, or, not, is, in, True, False, None

#! 내장 함수 이름 덮어쓰기 절대 금지!
# print = "넌 이제 못써"
# print(10) # 함수가 문자열이 되어서 더이상 사용하지 못함

# 대소문자 구분 필수
# temp = 25
# Temp = 100
# print(temp)
# print(Temp)

# 파이썬에서는 snake_case 사용
# snake_case = 42 # 값의 의미가 드러나는 좋은 이름 짓기!
# print(snake_case)  # 42

# * camelCaseIsGood
# * PascalCaseIsGood
# * kebab-case-is-good

# 변수에 다른 변수 할당하는 케이스
a = 10
b = a
a = 99
print(b)

# 한 줄에 여러 변수 만들기
x, y, z = 10, 20, 30
print(x, y, z)  # 10 20 30
print(x + z)  # 40

# 변수에 주석 달기
temp = 25  # 온도(섭씨)
count = 3  # 센서 개수

# 변수 사용하기 전에 반드시 할당하기
# 미할당 시 NameError 발생
my_name = "토드"
print(my_name)

# ? 실습 1 변수 만들고 출력하기

# * 01
temp = 25
print(temp)  # 25

# * 02
name = "센서A"
print(name)  # 센서A

# ? 실습 2 앞코드 수정하기

# * 03
temp = 25
print(temp)  # 25
temp = 30
print(temp)  # 30
# print(temperature)  # NameError: name 'temperature' is not defined

# ? 실습 3 직접 변수 만들어 출력하기

# * 04
my_number = 7
print(my_number)  # 7

# * 05
mood = "happy"
print(mood)  # happy

# ? 실습 4 나이, 점수, 개수 변수로 표현

# * 06
age = 27
label = "나이"
print(label)  # 나이
print(age)  # 27

# ? 실습 5 변수 값 바꿔가며 추적하기

# * 07
x = 10
print(x)  # 10
x = x + 5
print(x)  # 15
x = x * 2
print(x)  # 30

# ? 실습 6 두 변수 값 옮기고 바꾸기

# * 08
a = 100
b = a
a = 999
print(a)  # 999
print(b)  # 100

# ? 실습 7 일부러 오류 내고 고치기

# * 09
print(temp)
temp = 25

# * 10
score = 90
print(score)  # 90
# print(Score)  # 90

# ? 실습 8 주석으로 변수 설명 달기

# * 11
temp = 25  # 온도(섭씨)
count = 3  # 센서 개수
# temp = 100
print(temp)  # 100

# ? 실습 9 값 예측 미니 퀴즈

# * 12
x = 5
x = 10
x = x + 1
print(x)  # 11

# ? 실습 10 정보 카드 만들기

# * 13
name = "센서A"
temp = 25
check = 30
print(name)  # 센서A
print(temp)  # 25
print(check)  # 30
print("센서A")

# ? 실습 11 변수 이름 다듬기

# * 14
# a = 25, b = 3
device_temp = 25
senseo_count = 3
print(device_temp)
print(senseo_count)

# ? 실습 12 변수 한 줄 만들기 도전
# * 15
x, y, z = 1, 2, 3
width, height = 4, 3
print(x)  # 1
print(y)  # 2
print(z)  # 3
print(width)  # 4
print(height)  # 3

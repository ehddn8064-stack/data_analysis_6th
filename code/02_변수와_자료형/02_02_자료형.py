#  정수 (int)
count = 3
age = 27
minus = -3
print("정수형 타입 :", type(count))  # int

#  실수 (float)
temp = 25.5
height = 173.50123
zero = 0.0
print("실수형 타입 :", type(zero))  # float

#  문자열 (str)
name_a = "센서A"
name_b = "센서B"
empty = ""
space = " "
not_number = "1234"
never_number = "123"
print(not_number + never_number)  # 숫자라면 1357, 문자열이라면 1234123
print("문자열 타입 :", type(empty))  # str

# 불리언 (bool)
is_ok = True
is_possible = False
# not_bool = true  #! 대문자 아닌 소문자로 시작하면 bool 아님!
string_is_not_bool = "True"  #! 따옴표를 씌우면 bool아니고 str이다.
print("불리언 타입 :", type(is_possible))  # bool

# bool은 비교 연산의 결과
print(3 > 2)  # True
print("안녕" == "hello")  # False

# 자료형(type) 불일치 케이스
# print(3 + "5") #! 자료형이 일치하지 않으면 연산 불가!
print(3 + 5.0)  # * 정수형과 실수형만 서로 연산 가능, 결과는 실수형

# 실수의 소수점 연산 특이케이스
# * 실수의 소수점 연산은 추가로 처리가 필요함
print(0.1 + 0.2)  # 0.30000000000000004

# ? 1. 여러 자료형 변수 만들기

print("=======1번=======")
count = 5
temp = 25.0
name = "센서"
is_ok = True
print(count, temp, name, is_ok)

# ? 2. type()으로 자료형 확인하기

print("=======2번=======")
print(type(count))
print(type(temp))
print(type(name))
print(type(is_ok))

# ? 3. 자료형 맞히기 퀴즈

print("=======3번=======")
print(type(100))  # int
print(type(100.0))  # float
print(type("100"))  # str

# ? 4. 문자열 숫자와 숫자 비교하기

print("=======4번=======")
print(5 + 25)
print("5" + "25")
print(25 + 25)
print("25" + "25")

# ? 5. bool 값 만들어 확인하기

print("=======5번=======")
print(3 > 2)  # True
print(5 == 5)  # True
print(type(25 > 5))  # bool

# ? 6. 변수의 자료형 변경하기

print("=======6번=======")
count = 5
print(type(count))
count = 5.0
print(type(count))
count = "5"
print(type(count))

# ? 7. 직접 자료형 변경하기

print("=======7번=======")
device_temp = 25
check_count = 5
device_name = "센서"
is_normal = True
print(device_temp, check_count, device_name, is_normal)

# # # input 함수
# name = input("나이를 입력하세요 :")
# print(name)

# # input 함수의 결과는 항상 문자열
# age = input("나이를 입력하세요 :")
# print(type(age))

# # 다양한 형변환
# # int -> float
# int_number = 30
# print("=====int -> float =====")
# print(float(int_number))
# print(type(float(int_number)))

# print("=====int -> str =====")
# print(str(int_number))
# print(type(str(int_number)))

# # float -> others
# float_number = 33.3
# print("=====int -> float =====")
# print(int(float_number))
# print(type(int(float_number)))

# print("=====float -> str =====")
# print(str(float_number))
# print(type(str(float_number)))

# # str -> others
# str_int_number = "40"
# str_float_number = "44.4"
# print("=====str(int) -> int =====")
# print(int(str_int_number))
# print(type(int(str_int_number)))

# #! 정수 형태와 완전히 같은 문자열만 변경 가능
# #! 실수 모양, 다른 일반 글자는 정수형으로 변경 불가
# print("=====str(float) -> int =====")
# # print(int(str_float_number))
# # print(type(int(str_float_number)))

# print("=====str(int) -> float =====")
# print(float(str_int_number))
# print(type(float(str_int_number)))

# print("=====str(float) -> float =====")
# print(float(str_float_number))
# print(type(float(str_float_number)))

# #! 숫자가 아닌 다른 문자들은 숫자형(정수, 실수)로 변경불가
# # print(int("안녕하세요"))
# # print(float("안녕하세요"))

# # 입력값 정수로 변환 후 계산
# age = int(input("나이를 입력하세요 :"))
# print("내년 나이 :", age + 1)

# # 정수를 문자열로 변환 후 계산
# # 원하는 결과 -> 나이 25
# age = 25
# print("나이 :", 25)
# message = "나이 : " + str(age)
# print(message)

# # 여러개 입력받아서 변환한 뒤 계산하기
# a = int(input("수1 : "))
# b = int(input("수2 : "))
# print("합 :", a + b)

# ? 1. 이름 입력받아 인사 출력
print("==========1번==========")
이름 = input("이름을 입력하세요 : ")
print("안녕하세요. ", 이름, "님!")

# ? 2. 숫자 입력받아 계산하기
print("==========2번==========")
현재_연도 = 2026
태어난_연도 = input("태어난 년도를 입력하세요 : ")
나이 = 현재_연도 - int(태어난_연도)
print("나이 : ", 나이, "살")

# ? 3. 여러 개의 값 입력받기
print("==========3번==========")
국가 = input("거주 국가를 입력하세요 : ")
도시 = input("거주 도시를 입력하세요 : ")
print(국가 + "의", 도시, "에서 거주하시는군요!")

# ? 4. 두 수 입력받아 사칙연산
print("==========4번==========")
숫자_1 = input("숫자 1을 입력하세요 : ")
숫자_2 = input("숫자 2을 입력하세요 : ")
print("합의 연산 결과 : ", int(숫자_1) + int(숫자_2))
print("빼기의 연산 결과 : ", int(숫자_1) - int(숫자_2))
print("곱의 연산 결과 : ", int(숫자_1) * int(숫자_2))
print("나누기의 연산 결과 : ", int(숫자_1) / int(숫자_2))
print("몫의 연산 결과 : ", int(숫자_1) // int(숫자_2))
print("나머지의 연산 결과 : ", int(숫자_1) % int(숫자_2))
print("제곱의 연산 결과 : ", int(숫자_1) ** int(숫자_2))

# ? 5. 입력값 비교해 출력하기
print("==========5번==========")
온도 = input("온도를 입력하세요 : ")
print("섧비 온도 80 이상 : ", int(온도) > 80)

# ? 6. 입력, 변환, 계산, 비교, 출력 (종합)
print("==========6번==========")
숫자_1 = input("숫자 1을 입력하세요 : ")
숫자_2 = input("숫자 2을 입력하세요 : ")
숫자_3 = input("숫자 3을 입력하세요 : ")
평균 = (int(숫자_1) + int(숫자_2) + int(숫자_3)) / 3
print("평균 : ", 평균)
print("점수 평균 60 이상 : ", int(평균) > 60)

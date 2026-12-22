# try:
#     temp = int(input())
# except ValueError:
#     print("똑바로 입력해라")
# except TypeError:
#     print("제대로 입력")
# except IndexError:
#     print("-")

# ? 1. 트레이스백으로 오류 원인 찾기
print("==============1번==============")
# # * 1
# text = "스물"
# temp = int(text)
# print(temp)
# # 에러 종류 : ValueError
# # 원인 : 문자열 "스물"을 정수로 변환할 수 없기 때문입니다.

# # * 2
# total = 100
# count = 0
# print(total / count)
# # 에러 종류 : ZeroDivisionError
# # 원인 : 숫자를 0으로 나눌 수 없기 때문입니다.

# # * 3
# print(sensor_id)
# sensor_id = "A2"
# print(sensor_id)
# # 에러 종류 : NameError
# # 원인 : 변수를 정의하기 전에 사용했기 때문입니다.

# ? 2. 온도 입력 오류 처리하기
print("==============2번==============")
# * 1. 온도 입력받기
text = input("온도: ")  # 입력값

# * 2. 정수 변환 시도
try:
    temp = int(text)  # 온도
    print(f"온도는 {temp}")

# * 3. 정수 변환 실패 시 오류 처리
except ValueError:
    print("정수를 입력하세요")

# * 4. 오류 발생 여부와 관계없이 출력
print("프로그램 계속")

# ? 3. 측정값에 따라 다른 안내 출력하기
print("==============3번==============")
# * 1. 측정값 입력받기
text = input("측정값: ")  # 입력값

# * 2. 실수 변환 및 나눗셈 시도
try:
    value = float(text)  # 측정값
    result = 100 / value  # 계산 결과
    print(result)

# * 3. 숫자로 변환할 수 없는 경우
except ValueError:
    print("숫자가 아닙니다")

# * 4. 0으로 나누는 경우
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다")

# * 5. 성공 여부와 관계없이 출력
print("계산 종료")

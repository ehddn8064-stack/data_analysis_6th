a = "asdf"

len("asdf")

# ? 1. 매개변수 1개 함수 만들기
print("==============1번==============")


def inspection(equipment_name):
    print(f"{equipment_name} 점검 시작")


inspection("압축기A")
inspection("펌프1")

# ? 2. 다중 매개변수로 센서값 계산하기
print("==============2번==============")


def report(name, temp):
    print(name + str(temp))


report(name="모터", temp="78도")
report(name="펌프", temp="92도")

# ? 3. 키워드 인자로 함수 호출하기
print("==============3번==============")


def report(name, temp):
    print(name, temp)


report(name="모터", temp=78)
report(name="펌프", temp=92)

# ? 4. 반환값으로 간단 게산기 만들기
print("==============4번==============")


def average(a, b):
    return (a + b) / 2


result = average(80, 90)
print(result)
new_result = average(result, 95)
print(new_result)

# ? 5. 센서 통계 함수 만들기
print("==============5번==============")


# 01. 센서값 목록을 받는 함수 정의
def sensor_statistics(values):  # 센서_통계(측정값_목록)

    # 02. 최솟값, 최댓값, 평균값 계산
    minimum = min(values)  # 최솟값
    maximum = max(values)  # 최댓값
    average = sum(values) / len(values)  # 평균값

    # 03. 세 값을 함께 반환
    return minimum, maximum, average


# 센서 측정값 목록
sensor_values = [78, 82, 88, 92]  # 센서값_목록

# 04. 반환값을 세 변수로 언패킹
min_value, max_value, avg_value = sensor_statistics(sensor_values)

# 결과 출력
print(min_value, max_value, avg_value)

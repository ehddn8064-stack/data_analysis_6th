def report(name, value, unit="도"):
    print(name + ": " + str(value) + unit)


report("압축기A", 75.3)  # unit 생략 → 기본값 "도"
report("펌프1", 7.2, "bar")  # "bar"로 덮어쓰기

message_a = "sdf"


def report(name, value, unit="도"):
    message = name + "." + str(value) + unit
    print(message)


report("압축기A", 75.3)  # unit 생략 → 기본값 "도"
report("펌프1", 7.2, "bar")  # "bar"로 덮어쓰기


# ? 1. 기본값 인자 함수 만들기
print("==============1번==============")


# 기본값이 있는 함수 정의
def status(temp, limit=90):  # * 점검(측정값, 기준값=90)
    if temp > limit:  # * 기준값보다 측정값이 크다면
        print(f"{temp} → 경고")  # * 경고 출력
    else:  # * 그외는
        print(f"{temp} → 정상")  # * 정상 출력


# 기준값을 생략하고 함수 호출
status(78)
status(95)
# 기준값을 직접 지정하여 호출
status(50, limit=40)  # * limit = 40으로 덮어쓰기

# ? 2. 지역변수 관찰하기
print("==============2번==============")


def calc():  # 계산
    result = 10 + 20  # 결과(지역변수)

    # 함수 내부에서 결과 출력
    print(result)


calc()  # * 함수 호출
# 함수 외부에서 결과 출력
# print(result)  # NameError 발생

#! 지역변수는 호출되는 함수가 실행하는 동안만 살아있기 때문에
#! 함수 밖에서 따로 호출하면 에러발생

# ? 3. 처리 흐름 만들기
print("==============3번==============")


# 두 수의 평균을 반환하는 함수
def average(a, b):  # * 평균(첫 번째 값, 두 번째 값)
    return (a + b) / 2  # * (첫 번째 값, 두 번째 값) 나누기 2를 한 후 반환


# 측정값을 받아 판정하는 함수
def judge(value):  # * 판정(측정값)
    if value > 90:  # * 측정값이 90보다 클 때
        print(f"{value} → 경고")  # * 경고 출력
    else:  # * 그 외는
        print(f"{value} → 정상")  # * 정상 출력


avg = average(80, 90)  # * 평균을 계산하고 반환값을 변수에 저장
judge(avg)  # * 평균값을 판정 함수에 전달

# ? 4. 센서 분석 함수 세트 만들기
print("==============4번==============")
values = [78, 92, 85]  # * 센서값 목록


# 센서값 목록의 평균을 반환하는 함수
def average(values):  # * 평균(센서값 목록)
    return sum(values) / len(values)  # * (평균의 합계 / 평균의 개수)를 한 후 반환


# 평균과 기준값을 받아 상태를 반환하는 함수
def status(avg, limit=90):  # * 상태(평균값, 기준값=90)
    if avg > limit:  # * 상태가 기준값보다 클 때
        return "경고"  # * 경고로 반환
    else:  # * 그 외는
        return "정상"  # * 정상으로 반환


# 평균 계산 및 상태 판정
avg = average(values)  # * 평균값
result = status(avg)  # * 판정 결과
print(avg, result)  # * 평균과 상태를 한 줄에 출력

# 튜플(tuple)
sensor = ("모터온도", 78)
print(sensor)
print(type(sensor))

one = (78,)  # 값이 하나일 때 ,가 있어야 튜플로 취급됨
not_tuple = 78

# 튜플 인덱싱
sensor = ("모터온도", 78, "C")
print(sensor[0])  # 모터온도
print(sensor[-1])  # C

# 튜플 슬라이싱
readings = (78, 80, 79, 95, 77)
print(readings[1:4])  # (80, 79, 95)
print(readings[:3])  # (78, 80, 79)
print(readings[2:])  # (79, 95, 77)

# 튜플 언패킹 (튜을의 가 값을 여러 변수에 한번에 할당)
a, b, c = (1, 2, 3)
print(a)
print(b)
print(c)
#! 변수의 튜플 원소의 개수가 일치하지 않으면 에러 발생
# a, b = (1, 2, 3)
# a, b, c = (1, 2)

# 튜플의 원본은 변하지 않는다
sensor = ("모터온도", 78)
# sensor[1] = 80

# 튜플 len(), count(), index()
status = ("정상", "정상", "경고", "정상", "경고")
print(len(status))  # 5
print(status.count("경고"))  # 2
print(status.index("경고"))  # 2

# 튜플 리스트
sensors = [("모터온도", 78), ("베어링 진동", 0.5), ("설비전류", 4.5)]
print(len(sensors))


# 튜플 리스트 처리
sensors = [("모터온도", 78), ("펌프압력", 95)]
for name, value in sensors:
    if value > 90:
        print(name, "경고")
print("종료")


sensor = ("모터온도", 78, (3, 5))
# print(sensor[0][1]) # "터"
# print(sensor[1][1]) #
print(sensor[2][1])  # 5

sensors = [(78, "모터온도"), (95, "베어링진동"), (32, "펌프압력")]
hot = sorted(sensors, reverse=True)  # 값이 앞이라 값 기준 정렬
print(hot[0])  # (95, "베어링진동") 가장 높은 센서

# 집합(set)
ids = {"S01", "S02", "S01"}
print(ids)
logs = ["S01", "S02", "S01", "S03"]
unique = set(logs)
print(unique)

alerts = {"S01", "S02"}
alerts.add("S03")
print(alerts)
alerts.add("S01")
print(alerts)

# in
alerts = {"S01", "S02", "S03"}
print("S02" in alerts)  # True
print("S09" in alerts)  # False
if "S02" in alerts:
    print("S02 정비 알림")

# set 메서드
line_a = {"S01", "S02", "S03"}
line_b = {"S03", "S04"}

# union() 합집합 연산
all_s = line_a.union(line_b)  # * line_a | line_b로도 가능
print(all_s)  # {'S01', 'S03', 'S04', 'S02'}

# intersection() 교집합 연산
common = line_a.intersection(line_b)  # * line_a | line_b로도 가능
print(common)  # {'S03'}

# difference() 차집합 연산
# * line_a | line_b로도 가능
print(line_a.difference(line_b))  # {'S01', 'S02'}
print(line_b.difference(line_a))  # {'S04'}


# ? 1. 센서를 튜플로 묶고 꺼내기
print("==============1번==============")
센서, 측정값 = ("모터온도", 78)
print(센서[0:5])
print(측정값)
print(센서, 측정값)

# ? 2. 튜플 리스트를 반복 처리하기
print("==============2번==============")
센서 = [("회전속도", 95), ("펌프압력", 100)]
print("[value가 90 초과인 센서]")
for name, value in 센서:
    if value > 90:
        print(name, "경고")

# ? 3. 중첩 튜플로 센서 위치 관리하기
print("==============3번==============")
센서 = [("모터온도", 80, (4, 9)), ("펌프압력", 90, (2, 7)), ("설비진동", 100, (7, 6))]
print("[전체 센서 정보]")
for 이름, 값, (x, y) in 센서:
    print(f"센서 이름 : {이름} / 위치 : ({x}, {y})")
print("\n[x가 5 이하인 센서]")
for 이름, 값, (x, y) in 센서:
    if x <= 5:
        print(이름)

# ? 4. 셋으로 중복 센서 제거하기
print("==============4번==============")
logs = ["S01", "S02", "S01", "S03", "S02"]
unique = set(logs)
print(unique)
print(f"종류 수 : {len(unique)}")

# ? 5. 두 라인의 센서 구성 비교하기
print("==============5번==============")
line_a = {"S01", "S02", "S03", "S05"}
line_b = {"S03", "S04", "S05"}
전체 = line_a.union(line_b)
공통 = line_a.intersection(line_b)
차이1 = line_a.difference(line_b)
차이2 = line_b.difference(line_a)
print(전체)
print(f"공통 : {공통}")
print(f"A만 : : {차이1}")
print(f"B만 : : {차이2}")

# ? 6. 두 시점의 이벤트 센서 추적하기
print("==============6번==============")
어제 = {"S01", "S02", "S03"}
오늘 = {"S02", "S03", "S05"}
print(f"신규 이상 : {오늘.difference(어제)}")
print(f"지속 이상 : {어제.intersection(오늘)}")

import csv
import os

readings = []  # 측정 기록
faults = set()  # 실제 이상 설비

file_path = os.path.join("data", "08_press.csv")  # 파일 경로

with open(file_path, "r", encoding="utf-8") as file:
    reader = csv.reader(file)  # CSV 읽기 객체
    header = next(reader)  # 헤더 제외

    for row in reader:
        equipment_id = row[0]  # 설비 ID
        vibration = float(row[3])  # 진동X

        # * 측정 기록에 설비 ID와 진동값 추가
        readings.append((equipment_id, vibration))

        # * 상태가 "1"이면 실제 이상 설비에 추가
        if row[5] == "1":
            faults.add(equipment_id)


current_limit = 0.20  # 기존 기준값
new_limit = 0.15  # 새로운 기준값


# * 기준값별 점검 대상 설비를 찾는 함수
def get_targets(readings, limit):  # * 점검 대상 찾기(측정 기록, 기준값)
    targets = set()  # * 점검 대상 설비를 저장할 빈 집합을 설정한다
    for equipment_id, vibration in readings:  # * 측정 기록에서 설비id, 진동값 찾고
        if abs(vibration) > limit:  # * 만약에 진동값의 절대값이 기준값을 초과 시
            targets.add(equipment_id)  # * 기준값 점검 대상 설비에 설비id를 추가
    return targets  # * 점검 대상을 반환


# * 두 집합을 비교하는 함수
def analyze(targets, faults):  # * 설비 분석(점검 대상 설비, 실제 이상 설비)
    return (
        targets & faults,
        faults - targets,
    )  # * 점검 대상 설비 & 실제 이상 설비, 점검 대상 설비 - 실제 이상설비


# * 점검 대상[기준값]은 점검 대상 설비와 같은 변수로 저장
inspection_targets = {}  # * 점검 대상 딕셔너리

# * [기존 기준값, 새로운 기준값]에서 기준값, 점검 대상 설비 찾으면
for limit in [current_limit, new_limit]:
    targets = get_targets(
        readings, limit
    )  # * 점검 대상 설비는 점검 대상 찾기(측정 기록, 기준값)
    inspection_targets[limit] = targets  # * 점검 대상[기준값]은 점검 대상 설비
    detected, missed = analyze(
        targets, faults
    )  # * 발견한 설비, 놓친 설비는 설비 분석(점검 대상 설비, 실제 이상 설비)
    # * 기준값 : 기준값 점검 대상의 설비 개수 / 발견한 설비의 개수 / 놓친 설비id로 출력한다
    print(
        f"{limit:.2f} : 기준  점검 {len(targets)}대 / 발견 {len(targets & faults)}대 / 놓친 설비 {sorted(faults - targets)}"
    )

# * 추가된 점검 대상은 점검 대상[새로운 기준값]에서 점검 대상[기존 기준값]을 뺀 것으로 저장한다
added = inspection_targets[new_limit] - inspection_targets[current_limit]

# * 추가 점검 이상 : 추가된 실제 이상 설비 / 추가된 정상 설비로 출력
print(f"추가 점검 이상 : {sorted(added & faults)} / 정상 {sorted(added - faults)}")

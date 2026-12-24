labels = ["A", "B", "C", "D"]
values = [1, 2, 3, 4]
data = [("A", 1), ("B", 2)]

new_dict = {}

for l, v in list(zip(labels, values)):
    if l not in new_dict:
        new_dict[l] = []
    new_dict[l].append(v)

for l, v in list(zip(labels, values)):
    new_dict.setdefault(l, []).append(v)

print(new_dict)

# ? 1. 검사 파일의 행 수 확인하기
print("==============1번==============")
import csv
import os


# * CSV 파일을 읽는 함수
def read_csv(file_path):  # 파일 읽기(파일 경로)
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.reader(file)  # CSV 읽기 객체
            header = next(reader, [])  # 첫 번째 행(열 이름)
            rows = list(reader)  # 나머지 전체 데이터 행

        return header, rows  # 열 이름과 데이터 행 반환

    except FileNotFoundError:
        print(f"파일 없음: {file_path}")
        return [], []  # 빈 리스트 두 개 반환


# * 파일 경로 설정
file_path = os.path.join("data", "09_ict_inspection_dirty.csv")

# * 함수 호출 및 반환값 저장
header, rows = read_csv(file_path)

# * 열 개수와 데이터 행 수 출력
print(f"열 {len(header)}개, 데이터 {len(rows)}행")

# ? 2. 부품별로 검사 기록 분류하기
print("==============2번==============")


# * 부품명별로 검사 기록을 분류하는 함수
def group_by_part(rows):
    groups = {}  # 부품별 검사 기록 딕셔너리
    missing_count = 0  # 부품명 누락 건수

    for row in rows:
        # * 부품명 칸이 없거나 비어 있으면 제외
        if len(row) < 2 or row[1].strip() == "":
            missing_count += 1
            continue

        part_name = row[1]  # 부품명

        # * 딕셔너리에 해당 부품명이 없으면 빈 리스트 생성
        if part_name not in groups:
            groups[part_name] = []

        # * 해당 부품의 목록에 전체 행 추가
        groups[part_name].append(row)

    return groups, missing_count


# * 함수 호출 및 반환값 저장
groups, missing_count = group_by_part(rows)

# * 부품 종류 수와 부품명 누락 건수 출력
print(f"부품 {len(groups)}종, 부품명 누락 {missing_count}건")

# ? 3. 숫자로 읽히는 측정값의 통게 구하기
print("==============3번==============")


# * 지정된 열의 통계를 구하는 함수
def get_statistics(rows, column_index):
    values = []  # 실수로 변환된 측정값 목록

    for row in rows:
        try:
            value = float(row[column_index])  # 측정값 실수 변환
            values.append(value)  # 측정값 목록에 추가

        except (IndexError, ValueError):
            continue  # 측정값 칸이 없거나 변환할 수 없으면 제외

    # * 숫자가 하나도 없으면 None 반환
    if len(values) == 0:
        return None

    # * 개수, 평균, 최대, 최소를 딕셔너리로 반환
    return {
        "count": len(values),
        "average": sum(values) / len(values),
        "maximum": max(values),
        "minimum": min(values),
    }


# * 전체 검사 기록에서 측정값 통계 구하기
statistics = get_statistics(rows, 2)  # 측정값 통계

# * 통계 결과 출력
if statistics is not None:
    print(f"개수 {statistics['count']}건, 평균 {statistics['average']:.2f}")
    print(f"최대 {statistics['maximum']}, 최소 {statistics['minimum']}")
else:
    print("집계할 측정값 없음")

# ? 4. 유효한 측정값과 제외 사유 구분하기
print("==============4번==============")


# * 유효한 측정값과 제외 사유를 구분하는 함수
def validate_rows(rows):
    valid_rows = []  # 유효한 검사 기록 목록
    excluded_rows = []  # 제외된 행 번호와 사유 목록

    for row_number, row in enumerate(rows, start=2):

        try:
            # * 측정값 열이 없는 경우
            if len(row) < 3:
                raise ValueError("열 없음")

            # * 측정값이 비어 있는 경우
            if row[2].strip() == "":
                raise ValueError("빈칸")

            # * 측정값을 실수로 변환
            try:
                value = float(row[2])
            except ValueError:
                raise ValueError("숫자 변환 실패")

            # * 측정값이 허용 범위를 벗어난 경우
            if value < 0 or value > 5000:
                raise ValueError("범위 밖")

            # * 검증을 통과한 전체 행을 목록에 추가
            valid_rows.append(row)

        except ValueError as error:
            # * 원본 행 번호와 제외 사유를 목록에 추가
            excluded_rows.append((row_number, str(error)))

    return valid_rows, excluded_rows


# * 함수 호출 및 반환값 저장
valid_rows, excluded_rows = validate_rows(rows)

# * 유효 건수와 제외 건수 출력
print(f"유효 {len(valid_rows)}건, 제외 {len(excluded_rows)}건")

# * 제외된 행 번호와 제외 사유 출력
print(excluded_rows)

# ? 5. 유효값 측정값으로 리포트 작성하기
print("==============5번==============")
# * 유효한 검사 기록의 측정값 통계 계산
valid_statistics = get_statistics(valid_rows, 2)

# * 유효한 측정값이 있는 경우에만 리포트 작성
if valid_statistics is not None:
    with open("09_report.txt", "w", encoding="utf-8") as file:
        file.write("=== ICT 검사 분석 리포트 ===\n")
        file.write(
            f"전체 {len(rows)}행, 유효 {len(valid_rows)}건, "
            f"제외 {len(excluded_rows)}건\n"
        )
        file.write("측정값 통계\n")
        file.write(f"평균 {valid_statistics['average']:.2f}\n")
        file.write(f"최대 {valid_statistics['maximum']}\n")
        file.write(f"최소 {valid_statistics['minimum']}\n")

    # * 저장한 리포트 파일을 다시 열어 출력
    with open("09_report.txt", "r", encoding="utf-8") as file:
        print(file.read())

else:
    print("유효한 측정값 없음")

# ? 6. 부품별 유효 건수 검산하기
print("==============6번==============")
# * 유효한 검사 기록을 부품별로 다시 분류
valid_groups, missing_count = group_by_part(valid_rows)

part_counts = {}  # 부품별 유효 건수 딕셔너리

# * 부품명을 오름차순으로 정렬하여 건수 저장
for part_name in sorted(valid_groups):
    part_counts[part_name] = len(valid_groups[part_name])

# * 부품별 유효 건수 합계 계산
total_count = sum(part_counts.values())

# * 합계와 전체 유효 행 수의 일치 여부 확인
is_match = total_count == len(valid_rows)

# * 부품별 건수, 합계, 일치 여부 출력
print(f"{part_counts} 합계 {total_count}건 {is_match}")


# * 선택 과제: 분류 전후 검사ID 일치 여부 확인
before_ids = []  # 분류 전 검사ID 목록
after_ids = []  # 분류 후 검사ID 목록

# * 분류 전 검사ID 저장
for row in valid_rows:
    before_ids.append(row[0])

# * 분류 후 검사ID 저장
for part_rows in valid_groups.values():
    for row in part_rows:
        after_ids.append(row[0])

# * 검사ID 목록을 정렬하여 일치 여부 확인
id_match = sorted(before_ids) == sorted(after_ids)

print(f"검사ID 일치 {id_match}")

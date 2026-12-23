# ? 1. 오류가 나도 파일이 닫힐까?
print("==============1번==============")
# * 1. CSV 파일을 읽기 모드로 열기
f = open("data/09_ict_inspection_dirty.csv", "r", encoding="utf-8")

try:
    # * 2. 첫 번째 줄 읽기 및 인덱스 입력받기
    line = f.readline()  # 첫 번째 줄
    index = int(input("인덱스: "))  # 인덱스

    # 해당 인덱스의 글자 출력
    print(line[index])

# * 3. 오류 발생 여부와 관계없이 파일 닫기
finally:
    f.close()
    print(f"파일 닫힘: {f.closed}")

# ? 2. 검사 파일의 측정값 합계 구하기
print("==============2번==============")
import csv
import os

# * 1. 파일명 입력 및 파일 경로 설정
filename = input("파일명: ")  # 파일명
file_path = os.path.join("data", filename)  # 파일 경로
total = 0.0  # 측정값 합계

try:
    # * 2. CSV 파일 열기 및 헤더 제외
    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.reader(file)  # CSV 읽기 객체
        next(reader, None)  # 헤더 제외

        # * 3. 세 번째 열의 측정값 합산
        for row in reader:
            try:
                value = float(row[2])  # 측정값
                total += value

            # * 4. 측정값이 없거나 실수로 변환할 수 없는 경우
            except (IndexError, ValueError):
                continue

# * 5. 파일이 존재하지 않는 경우
except FileNotFoundError:
    print("파일 없음")

# * 6. 합계를 소수 둘째 자리까지 출력
print(f"합계: {total:.2f}")

# ? 3. 합계에서 빠진 검사 기록 확인하기
print("==============3번==============")
import csv
import os

filename = "09_ict_inspection_dirty.csv"  # 파일명
file_path = os.path.join("data", filename)  # 파일 경로

total = 0.0  # 측정값 합계
total_count = 0  # 전체 건수
values = []  # 정상적으로 변환된 측정값 목록

reasons = {"빈칸": 0, "문자": 0, "칸 없음": 0}  # 제외 사유

try:
    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.reader(file)  # CSV 읽기 객체
        next(reader, None)  # 헤더 제외

        for row in reader:
            total_count += 1  # 전체 건수 증가

            try:
                value = float(row[2])  # 측정값 실수 변환
                total += value  # 측정값 합산
                values.append(value)  # 측정값 목록에 추가

            except IndexError:
                reasons["칸 없음"] += 1  # 측정값 칸이 없는 경우

            except ValueError:
                if row[2].strip() == "":
                    reasons["빈칸"] += 1  # 측정값이 빈칸인 경우
                else:
                    reasons["문자"] += 1  # 측정값이 문자인 경우

except FileNotFoundError:
    print("파일 없음")

valid_count = len(values)  # 집계 건수
skipped_count = sum(reasons.values())  # 제외 건수

# * 전체 건수, 집계 건수, 제외 건수, 합계 출력
print(
    f"전체 {total_count}건, 집계 {valid_count}건, "
    f"제외 {skipped_count}건, 합계 {total:.2f}"
)

# * 사유별 제외 건수 출력
print(reasons)
# ? 4. 검사 파일 하나가 빠져도 계속 읽기
print("==============4번==============")
import csv
import os

# * 읽을 파일 목록
filenames = [
    "09_ict_inspection.csv",
    "09_없는파일.csv",
    "09_ict_inspection_dirty.csv",
]

read_count = 0  # 끝까지 읽은 파일 수

# * 파일 목록에서 파일명을 하나씩 가져오기
for filename in filenames:
    file_path = os.path.join("data", filename)  # 파일 경로

    try:
        # * CSV 파일 열기
        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.reader(file)  # CSV 읽기 객체

            # * 파일의 모든 행을 끝까지 읽기
            for row in reader:
                pass

        read_count += 1  # 읽은 파일 수 증가

    # * 파일이 존재하지 않으면 다음 파일로 넘어가기
    except FileNotFoundError:
        print(f"파일 없음: {filename}")
        continue

# * 끝까지 읽은 파일 수 출력
print(f"읽은 파일: {read_count}개")

# ? 5. 측정 실패 표시가 평균에 미치는 영향
print("==============5번==============")


# * 측정값의 범위를 검증하는 함수
def validate(value, lower, upper):
    value = float(value)  # 측정값 실수 변환

    if value < lower or value > upper:
        raise ValueError("범위 초과")

    return value


lower = 0  # 하한
upper = 5000  # 상한

# * 검증할 테스트 데이터
test_values = ["0", "5000", "결측", "-999", "5001"]

# * 테스트 데이터의 통과 여부 확인
for value in test_values:
    try:
        validate(value, lower, upper)
        print(f"{value}: 통과")

    except ValueError:
        print(f"{value}: 실패")


# * 검증을 통과한 측정값을 저장할 리스트
valid_values = []

# * 실습 3번의 측정값 검증
for value in values:
    try:
        valid_value = validate(value, lower, upper)
        valid_values.append(valid_value)

    except ValueError:
        continue


# * 검증 전후 평균 계산
before_avg = sum(values) / len(values)
after_avg = sum(valid_values) / len(valid_values)

# * 검증 전후 건수 및 평균 출력
print(f"검증 전 {len(values)}건, 평균 {before_avg:.2f}")
print(f"검증 후 {len(valid_values)}건, 평균 {after_avg:.2f}")

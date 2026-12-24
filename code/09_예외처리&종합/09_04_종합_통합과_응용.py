# ? 1. 검사 파일을 요약하는 함수 만들기
print("==============1번==============")
import csv


# * 검사 파일을 분석하는 함수
def analyze(file_path, column_index=2, lower=0, upper=5000):
    total = 0  # 전체 검사 건수
    values = []  # 유효한 측정값 목록

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.reader(file)  # CSV 읽기 객체
            next(reader, None)  # 헤더 제외

            for row in reader:
                total += 1  # 전체 검사 건수 증가

                try:
                    value = float(row[column_index])  # 측정값 실수 변환

                    # * 측정값이 허용 범위를 벗어나면 예외 발생
                    if not lower <= value <= upper:
                        raise ValueError("범위 밖")

                    values.append(value)  # 유효한 측정값 추가

                except (IndexError, ValueError):
                    continue  # 유효하지 않은 행 제외

    except FileNotFoundError:
        print(f"파일 없음: {file_path}")
        return None

    # * 전체 건수와 유효 건수를 딕셔너리에 저장
    result = {
        "total": total,
        "valid": len(values),
    }

    # * 유효한 측정값이 있을 때만 평균 계산
    if len(values) > 0:
        result["mean"] = round(sum(values) / len(values), 2)

    return result


# * 함수 호출 및 결과 출력
result = analyze("data/09_ict_inspection_dirty.csv")
print(result)

# ? 2. 파일이 누락된 날의 분석 결과 확인하기
print("==============2번==============")
# * 실습 1번 마지막 두 줄 삭제
# * result = analyze("data/09_ict_inspection_dirty.csv")
# * print(result)
import os

# * 분석할 파일 목록
filenames = [
    "09_ict_inspection.csv",
    "09_없는파일.csv",
    "09_ict_inspection_dirty.csv",
]

# * 파일을 순서대로 분석
for filename in filenames:
    file_path = os.path.join("data", filename)  # 파일 경로
    result = analyze(file_path)  # 검사 파일 분석 결과

    # * 파일이 존재하는 경우에만 경로와 결과 출력
    if result is not None:
        print(file_path, result)

# * 측정값 범위를 9000 이상 9999 이하로 변경하여 분석
file_path = os.path.join("data", "09_ict_inspection_dirty.csv")

result = analyze(file_path, 2, 9000, 9999)

# * 추가 분석 결과 출력
print(file_path, result)

# ? 3. 측정값과 기준값의 유효 건수 비교하기
print("==============3번==============")
import os

# * 분석할 파일 목록
filenames = [
    "09_ict_inspection.csv",
    "09_없는파일.csv",
    "09_ict_inspection_dirty.csv",
]

# * 파일을 순서대로 분석
for filename in filenames:
    file_path = os.path.join("data", filename)  # 파일 경로
    result = analyze(file_path)  # 검사 파일 분석 결과

    # * 파일이 존재하는 경우에만 경로와 결과 출력
    if result is not None:
        print(file_path, result)

# * 측정값 범위를 9000 이상 9999 이하로 변경하여 분석
file_path = os.path.join("data", "09_ict_inspection_dirty.csv")

result = analyze(file_path, 2, 9000, 9999)

# * 추가 분석 결과 출력
print(file_path, result)

# * 분석할 파일 경로 설정
file_path = "data/09_ict_inspection_dirty.csv"

# * 측정값 분석 (세 번째 열, 0 이상 5000 이하)
measurement_result = analyze(file_path, 2, 0, 5000)

# * 기준값 분석 (네 번째 열, 0 이상 12000 이하)
standard_result = analyze(file_path, 3, 0, 12000)

# * 측정값과 기준값 분석 결과 출력
print("측정값", measurement_result)
print("기준값", standard_result)

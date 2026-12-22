# ? 1. open으로 파일 읽기
print("==============1번==============")
# * 1. 파일을 읽기 모드와 UTF-8 인코딩으로 열기
file = open("data/08_press.csv", "r", encoding="utf-8")

# * 2. 파일 전체를 하나의 문자열로 읽고 출력하기
content = file.read()  # 전체 내용
print(content)
file.close()

# * 3. 같은 파일을 다시 열기
file = open("data/08_press.csv", "r", encoding="utf-8")

# * 4. 파일의 각 줄을 리스트로 읽고 출력하기
lines = file.readlines()  # 줄 목록
print(lines)
file.close()

# ? 2. with open으로 파일에 쓰기
print("==============2번==============")
# * 1. 파일을 쓰기 모드와 UTF-8 인코딩으로 열기
with open("08_out.txt", "w", encoding="utf-8") as file:
    # 2. 파일에 내용 쓰기
    file.write("프레스 점검 시작\n")
    file.write("이상 없음\n")

# * 3. with 블록이 끝나면 파일이 자동으로 닫힘

# * 4. 파일을 읽기 모드로 다시 열고 출력하기
with open("08_out.txt", "r", encoding="utf-8") as file:
    content = file.read()  # 파일 내용
    print(content)

# ? 3. a모드로 기록 이어붙이기
print("==============3번==============")
# * 1. 파일을 추가 모드와 UTF-8 인코딩으로 열기
with open("08_log.txt", "a", encoding="utf-8") as file:
    # * 2. 기존 내용 뒤에 새로운 기록 추가
    file.write("추가 기록\n")

# * 3. 파일을 읽기 모드로 다시 열고 전체 내용 출력
with open("08_log.txt", "r", encoding="utf-8") as file:
    print(file.read())

# ? 4. csv.reader로 CSV읽기
print("==============4번==============")
# * 1. csv 모듈 가져오기
import csv

# * 2. CSV 파일을 읽기 모드와 UTF-8 인코딩으로 열기
with open("data/08_press.csv", "r", encoding="utf-8") as file:
    # * 3. reader 객체 만들기
    reader = csv.reader(file)  # CSV 읽기 객체

    # * 4. 각 행을 하나씩 꺼내 출력하기
    for row in reader:  # 행
        print(row)

# ? 5. csv.writer로 CSV 쓰기
print("==============5번==============")
# * 1. csv 모듈 가져오기
import csv

header = ["설비ID", "상태"]  # 헤더
rows = [["PRESS-10", 1], ["PRESS-11", 1]]  # 데이터 행

# * 2. CSV 파일을 쓰기 모드로 열기
with open("08_summary.csv", "w", encoding="utf-8", newline="") as file:
    # * 3. writer 객체 만들기
    writer = csv.writer(file)  # CSV 쓰기 객체

    # * 4. 헤더 먼저 작성하기
    writer.writerow(header)

    # * 5. 데이터 행을 하나씩 작성하기
    for row in rows:
        writer.writerow(row)

# ? 6. CSV 읽어 조건 저장하기
print("==============6번==============")
# * 1. csv 모듈 가져오기
import csv

fail_rows = []  # 이상 설비 데이터 목록

# * 2. CSV 파일을 읽기 모드로 열기
with open("data/08_press.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)  # CSV 읽기 객체
    header = next(reader)  # 첫 번째 행인 헤더 저장

    # * 3. 상태가 "1"인 행만 리스트에 추가하기
    for row in reader:
        if row[5] == "1":
            fail_rows.append(row)

# * 4. 새로운 CSV 파일에 헤더와 이상 설비 데이터 저장
with open("08_fail.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)  # CSV 쓰기 객체
    writer.writerow(header)

    for row in fail_rows:
        writer.writerow(row)

import math
import datetime as dt
import os

result = math.sqrt(16)
print(result)  # 출력: 4.0

now = dt.datetime.now()
print(now)
print(type(now))  # <class 'datetime.datetime'>
print(type(dt))

print(os.getcwd())
print(os.listdir("data"))

path = os.path.join("data", "08_press.csv")
if os.path.exists(path):
    print("파일 있음", path)

# ? 1. import 세 방식으로 모듈 가져오기
print("==============1번==============")
# * 1번
import math

print(math.sqrt(16), math.ceil(4.2))

# * 2번
from math import sqrt, ceil

print(sqrt(16), ceil(4.2))

# * 3번
import math as m

print(m.sqrt(16), m.ceil(4.2))

# ? 2. import 세 방식으로 모듈 가져오기
print("==============2번==============")

# * 1. random과 math 모듈 가져오기
import random
import math

# * 2. 1~100 사이의 무작위 정수 생성 및 출력
sensor_value = random.randint(1, 100)  # 센서값
print(sensor_value)

# * 3. 센서값의 제곱근 계산 및 출력
sqrt_value = math.sqrt(sensor_value)  # 제곱근
print(sqrt_value)

# ? 3. os로 폴더 목록 살펴보기
print("==============3번==============")
# * 1. os 모듈 가져오기
import os

# * 2. 현재 작업 폴더 경로 출력
print(os.getcwd())

# * 3. data 폴더의 항목 목록을 변수에 저장
files = os.listdir("data")  # 파일 목록

# * 4. 모든 항목의 이름을 하나씩 출력
print("전체 파일 목록")
for file in files:
    print(file)

# * 5. .csv로 끝나는 항목만 출력
print("CSV 파일 목록")
for file in files:
    if file.endswith(".csv"):
        print(file)

# ? 4. os로 파일 존재 확인하기
print("==============4번==============")
# * 1. os 모듈 가져오기
import os

# * 2. 폴더명과 파일명을 연결하여 경로 만들기
file_path = os.path.join("data", "08_press.csv")  # 파일 경로

# * 3. 해당 경로의 존재 여부 확인 및 출력
exists = os.path.exists(file_path)  # 파일 존재 여부
print(exists)

# * 4. 파일 존재 여부에 따라 메시지 출력
if exists:
    print("파일 있음")
else:
    print("파일 없음")

# ? 5. datetime으로 점검 기록 남기기
print("==============5번==============")
# * 1. os와 datetime 모듈 가져오기
import os
import datetime

# * 2. data 폴더의 전체 항목 수 구하기
file_count = len(os.listdir("data"))  # 전체 항목 수

# * 3. 현재 시각을 구해 변수에 저장
inspection_time = datetime.datetime.now()  # 점검 시각

# * 4. 항목 수와 점검 시각을 한 줄로 출력
print(f"항목 {file_count}개, 점검 시각 {inspection_time}")

# ? 6. 폴더에서 csv파일만 골라내기
print("==============6번==============")
# * 1. os 모듈 가져오기 및 폴더 목록 구하기
import os

files = os.listdir("data")  # 전체 항목 목록

# * 2. CSV 파일만 빈 리스트에 모으기
csv_files = []  # CSV 파일 목록

for file in files:
    if file.endswith(".csv"):
        csv_files.append(file)

# * 3. CSV 파일 경로 만들기 및 출력
print("[CSV]")

for file in csv_files:
    file_path = os.path.join("data", file)  # 파일 경로
    print(f" - {file_path}")

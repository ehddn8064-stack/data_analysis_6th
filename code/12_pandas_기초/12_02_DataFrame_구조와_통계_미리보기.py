# ? 1. 앞뒤를 미리 보고 첫인상 잡기
print("==============1번==============")
import pandas as pd

file_path = "data/12_metro_compressor.csv"  # 파일 경로

# * 1. 압축기 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 2. 처음 5행 출력하기
print(df.head())

# * 3. 마지막 5행 출력하기
print(df.tail())

# * 4. 처음 3행과 마지막 10행 출력하기
print(df.head(3))
print(df.tail(10))

# * 5. 처음 5행에서 결측값 확인하기
print(df.head().isna())

# * 마지막 인덱스 확인하기
print(df.index[-1])

# ? 2. 표의 뼈대 읽기
print("==============2번==============")
import pandas as pd

file_path = "data/12_metro_digital.csv"  # 파일 경로

# * 1. 디지털 신호 파일을 불러오고 데이터 크기 출력하기
df = pd.read_csv(file_path, encoding="utf-8")
print(df.shape)

# * 2. 열 이름 목록 출력하기
print(df.columns.tolist())

# * 3. 열별 자료형 출력하기
print(df.dtypes)

# * 4. 처음 5행 출력하기
print(df.head())

# * 5. 데이터의 특징을 한 문장으로 정리하기
# 이 표는 120행 4열로 구성되어 있으며,
# 숫자 열 3개와 글자 열 1개로 이루어진 디지털 신호 데이터이다.
# 디지털 신호값은 0과 1로 구성되어 있다.

# ? 3. info로 결측까지 한 번에 보기
print("==============3번==============")
import pandas as pd

file_path = "data/12_metro_compressor.csv"  # 파일 경로

# * 1. 압축기 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 2. 데이터의 크기, 자료형, 결측 정보 확인하기
df.info()

# * 3. 전체 행 수 구하기
total_count = len(df)  # 전체 행 수
print("전체 행 수:", total_count)

# * 4. 열별 결측값이 아닌 값의 개수 구하기
valid_count = df.count()  # 정상적으로 기록된 값의 개수

# * 5. 전체 행 수에서 결측값이 아닌 값의 개수 빼기
missing_count = total_count - valid_count  # 결측값 개수

# * 6. 결측값이 있는 열만 출력하기
print(missing_count[missing_count > 0])

# ? 4. 통계 요약에서 이상 신호 찾기
print("==============4번==============")
import pandas as pd
import numpy as np

file_path = "data/12_metro_compressor.csv"  # 파일 경로

# * 1. 압축기 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 2. 데이터의 통계 요약 출력하기
print(df.describe())

# * 3. 각 숫자 열의 평균과 중앙값 비교하기
summary = df.describe()
print(summary.loc[["mean", "50%"]].round(2))

# * 4. 모터전류와 가동상태를 각각 배열로 변환하기
current = df["모터전류"].to_numpy()  # 모터전류
status = df["가동상태"].to_numpy()  # 가동상태

# * 5. 모터전류의 평균과 중앙값 구하기
mean = np.mean(current)  # 평균
median = np.median(current)  # 중앙값

# * 6. 가동과 정지 상태의 모터전류를 각각 추출하기
running = current[status == 1]  # 가동 상태
stopped = current[status == 0]  # 정지 상태

# * 7. 가동 상태와 정지 상태의 평균 구하기
running_mean = np.mean(running)  # 가동 평균
stopped_mean = np.mean(stopped)  # 정지 평균

# * 8. 결과 출력하기
print(f"모터전류 평균: {mean:.2f}")
print(f"모터전류 중앙값: {median:.2f}")
print(f"가동 평균: {running_mean:.2f}")
print(f"정지 평균: {stopped_mean:.2f}")

# ? 5. 성격이 다른 두 파일 비교하기
print("==============5번==============")
import pandas as pd

# * 1. 압축기 파일과 디지털 신호 파일 불러오기
compressor = pd.read_csv(
    "data/12_metro_compressor.csv",
    encoding="utf-8",
)

digital = pd.read_csv(
    "data/12_metro_digital.csv",
    encoding="utf-8",
)

# * 2. 두 데이터의 크기 비교하기
print("압축기 데이터:", compressor.shape)
print("디지털 데이터:", digital.shape)

# * 3. 두 데이터의 자료형 비교하기
print("압축기 자료형")
print(compressor.dtypes)

print("디지털 자료형")
print(digital.dtypes)

# * 4. 두 데이터의 구조 요약 확인하기
print("압축기 구조 요약")
compressor.info()

print("디지털 구조 요약")
digital.info()

# * 5. 전체 결측값 개수 비교하기
print("압축기 결측값:", compressor.isna().sum().sum())
print("디지털 결측값:", digital.isna().sum().sum())

# * 6. 디지털 신호의 열별 고유값 확인하기
for col in digital.select_dtypes(include="number").columns:
    print(col, digital[col].unique())

# * 7. 저압스위치 데이터를 배열로 꺼내기
low_pressure = digital["저압스위치"].to_numpy()

print(low_pressure)

# * 8. 저압스위치의 모든 값이 0인지 확인하기
print((low_pressure == 0).all())

# ? 6. 탐색 리포트 만들기
print("==============6번==============")
import pandas as pd

file_path = "data/12_metro_small.csv"  # 파일 경로

# * 1. 압축기 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 2. 데이터의 앞부분 확인하기
print(df.head())

# * 3. 데이터의 크기와 결측값 개수 구하기
rows, cols = df.shape  # 행 수, 열 수
missing_count = df.isna().sum().sum()  # 전체 결측값 개수

# * 4. 통계 요약 확인하기
print(df.describe())

# * 5. 모터전류의 평균과 중앙값 구하기
current_mean = df["모터전류"].mean()  # 평균
current_median = df["모터전류"].median()  # 중앙값

# * 6. 다섯 줄의 탐색 리포트 출력하기
print("==============탐색 리포트==============")

print("데이터 종류: 압축기 센서 측정 데이터")
print(f"데이터 크기: {rows}행 {cols}열")
print(f"결측값 개수: {missing_count}건")
print(f"모터전류 평균: {current_mean:.2f}, 중앙값: {current_median:.2f}")
print("추가 분석: 가동 상태와 정지 상태의 모터전류를 비교할 필요가 있다.")

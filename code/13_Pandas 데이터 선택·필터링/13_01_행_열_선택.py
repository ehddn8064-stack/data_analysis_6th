# ? 1. 열 골라 꺼내기
print("==============1번==============")
import pandas as pd

file_path = "data/13_diecasting_small.csv"  # 파일 경로

# * 1. 다이캐스팅 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 2. 형체력 열 하나를 대괄호 한 겹으로 선택하기
force = df["형체력"]  # 형체력

print(type(force))
print(force.head(3))

# * 3. 형체력과 실린더압력을 대괄호 두 겹으로 선택하기
selected = df[["형체력", "실린더압력"]]  # 선택한 두 열

print(type(selected))
print(selected.shape)

# * 4. 형체력 열 하나를 대괄호 두 겹으로 선택하기
force_df = df[["형체력"]]  # 형체력 데이터프레임

print(type(force_df))
print(force_df.shape)

# ? 2. 라벨과 번호로 행 골라내기
print("==============2번==============")
import pandas as pd

file_path = "data/13_diecasting_small.csv"

# * 1. CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 열 이름에 포함된 불필요한 공백 제거하기
df.columns = df.columns.str.strip()

# * 첫 번째 열의 이름 가져오기
shot_col = df.columns[0]  # 샷 번호 열 이름

# * 2. 정렬 전 샷 번호 출력하기
print("정렬 전")
print(df.loc[0, shot_col])
print(df.iloc[0, 0])

# * 3. 형체력을 기준으로 내림차순 정렬하기
sorted_df = df.sort_values("형체력", ascending=False)

# * 4. 정렬 후 샷 번호 출력하기
print("정렬 후")
print(sorted_df.loc[0, shot_col])
print(sorted_df.iloc[0, 0])
# ? 3. 행과 열을 함께 잘라내기
print("==============3번==============")
import pandas as pd

file_path = "data/13_diecasting_small.csv"  # 파일 경로

# * 1. 다이캐스팅 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 열 이름의 불필요한 공백 제거하기
df.columns = df.columns.str.strip()

# * 2. 전체 열 이름 출력하기
print(df.columns.tolist())

# * 3. loc를 사용하여 앞 5행의 실린더압력과 형체력 추출하기
loc_data = df.loc[0:4, ["실린더압력", "형체력"]]

print(loc_data)
print(loc_data.shape)

# * 4. 실린더압력과 형체력의 열 위치 구하기
pressure_idx = df.columns.get_loc("실린더압력")  # 실린더압력 열 번호
force_idx = df.columns.get_loc("형체력")  # 형체력 열 번호

# * 5. iloc를 사용하여 같은 영역 추출하기
iloc_data = df.iloc[0:5, [pressure_idx, force_idx]]

print(iloc_data)
print(iloc_data.shape)

# * 6. 두 결과가 같은지 확인하기
print(loc_data.equals(iloc_data))

# ? 4. 필요한 구간만 뽑아내기
print("==============4번==============")
import pandas as pd

file_path = "data/13_diecasting_shot.csv"

# * 1. 다이캐스팅 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 열 이름의 불필요한 공백 제거하기
df.columns = df.columns.str.strip()

# * 2. 전체 데이터 크기 확인하기
print(df.shape)

# * 3. 전체 열 이름 확인하기
print(df.columns.tolist())

# * 4. 앞 10행에서 설비ID, 비스킷두께, 품질등급 추출하기
selected = df.loc[0:9, ["설비ID", "비스킷두께", "품질등급"]]

print(selected)
print(selected.shape)

# * 5. 마지막 5행의 모든 열 추출하기
last_data = df.iloc[-5:, :]

print(last_data)
print(last_data.shape)

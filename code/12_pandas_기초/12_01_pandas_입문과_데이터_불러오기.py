import pandas as pd
from viewdt import viewdt as vd

# * CSV 파일 불러오기
data = pd.read_csv(
    "data/10_mct_tool.csv",
    encoding="utf-8",
)

# * 데이터프레임 생성
df = pd.DataFrame(data)

# * 데이터 표 출력
vd(df).show()

# ? 1. 설비 센서 파일 불러와 확인하기
print("==============1번==============")
import pandas as pd

file_path = "data/12_metro_compressor.csv"

# * CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 데이터의 행과 열 개수 확인하기
print(df.shape)

# * 처음 5행 출력하기
print(df.head())

# * 열별 결측값 개수 확인하기
print(df.isna().sum())

# ? 2. 필요한 열만 이름으로 골라 읽기
print("==============2번==============")
import pandas as pd

file_path = "data/12_metro_compressor.csv"

# * 필요한 세 개의 열만 불러오기
selected = pd.read_csv(
    file_path,
    usecols=["측정시각", "오일온도", "모터전류"],
    encoding="utf-8",
)

# * 선택한 데이터의 형태 출력하기
print(selected.shape)

# * 처음 20행만 불러오기
first_20 = pd.read_csv(
    file_path,
    nrows=20,
    encoding="utf-8",
)

# * 처음 20행의 데이터 형태 출력하기
print(first_20.shape)

# ? 3. 구분자와 인코딩 맞춰 읽기
print("==============3번==============")
import pandas as pd

file_path = "data/12_metro_compressor_semicolon.csv"

# * 구분자를 설정하지 않고 불러오기
df = pd.read_csv(file_path)

# * 데이터 형태 출력하기
print(df.shape)

# * 세미콜론 구분자와 인코딩을 설정하여 불러오기
fixed_df = pd.read_csv(
    file_path,
    sep=";",
    encoding="utf-8",
)

# * 수정된 데이터 형태 출력하기
print(fixed_df.shape)

# * 한글 열 이름 확인하기
print(fixed_df.columns.tolist())

# ? 4. 옵션을 한 번에 적용해 읽기
print("==============4번==============")
import pandas as pd

file_path = "data/12_metro_compressor_semicolon.csv"

# * 구분자, 인코딩, 열 선택, 행 제한을 한 번에 적용하기
df = pd.read_csv(
    file_path,
    sep=";",
    encoding="utf-8",
    usecols=["측정시각", "오일온도", "모터전류"],
    nrows=50,
)

# * 데이터 형태 출력하기
print(df.shape)

# * 처음 5행 출력하기
print(df.head())

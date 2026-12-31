import pandas as pd
import numpy as np

df = pd.read_csv("data/13_diecasting_shot.csv")
print(df[df["비스킷두께"] >= 16].shape)

# arr = np.genfromtxt("data/13_diecasting_shot.csv", delimiter=",", skip_header=1)
# print(arr[arr[:, 5] >= 16].shape)

# isin 값이 있는지 검사
quality_condition = df["품질등급"].isin(["주의", "불량"])
print(df[quality_condition])

print(df[df["비스킷두께"].between(10, 16, inclusive="neither")].shape)
# (117, 8)
# (104, 8)

print(df[df["설비ID"].str.contains("A")].shape)  # (111, 8)

# sort_values
sorted = df.sort_values(["품질등급", "비스킷두께"], ascending=[True, False])
print(sorted.head(10))

# 복사본을 명확하게 지정해서 수정
df_copy = df[df["샷"] == 1].copy()
df_copy["비스킷두께"] = 20.0

# 원본을 정확히 겨냥해서 수정
df.loc[df["샷"] == 1, "비스킷두께"] = 20.0

# ? 1. 한 조건으로 행 거르기
print("==============1번==============")
# 목표
# 비스킷두께가 16 이상인 샷을 골라내고, 정반대 조건과 개수를 더해 확인
#
# 1. 200줄짜리 다이캐스팅 로그를 읽어 전체 크기를 확인
# 2. 비스킷두께가 16 이상이라는 조건을 만들어 참의 개수를 출력
# 3. 그 조건으로 행을 골라 행 수를 출력
# 4. 16 미만 조건도 만들어 두 개수를 더한 뒤 전체와 비교
#
# 예상 결과
# 조건에 맞는 줄 74 · 반대 조건 112 · 둘을 더해도 186으로 200에 못 미침

file_path = "data/13_diecasting_shot.csv"

# 이 아래에 풀이를 작성하세요.
import pandas as pd

file_path = "data/13_diecasting_shot.csv"

# * 1. CSV 파일 불러오기 및 전체 크기 확인
df = pd.read_csv(file_path, encoding="utf-8")
print(df.shape)

# * 2. 비스킷두께가 16 이상인 조건 만들기
condition = df["비스킷두께"] >= 16  # 16 이상 조건
count = condition.sum()  # 조건을 만족하는 개수
print(count)

# * 3. 조건을 만족하는 행 추출 및 행 수 출력
selected = df[condition]  # 조건을 만족하는 데이터
print(selected.shape[0])

# * 4. 비스킷두께가 16 미만인 조건 만들기
under_condition = df["비스킷두께"] < 16  # 16 미만 조건
under_count = under_condition.sum()  # 16 미만 개수
print(under_count)

# * 5. 두 조건의 개수를 더하고 전체 행 수와 비교
total_count = count + under_count  # 두 조건의 합
print(total_count)
print(len(df))

# * 6. 결측값 개수 확인
missing_count = df["비스킷두께"].isna().sum()
print(missing_count)

# ? 2. 두 조건 묶기
print("==============2번==============")
# 목표
# 비스킷두께와 사이클타임 두 조건을 각각 ‘그리고’와 ‘또는’으로 묶어 개수를 비교
#
# 1. 200줄짜리 다이캐스팅 로그를 읽어 변수에 담기
# 2. 비스킷두께 16 이상과 사이클타임 25 이상을 각각 괄호로 감싸 &로 묶기
# 3. 같은 두 조건을 또는으로 묶어 줄 수를 비교
# 4. 품질등급이 불량인 조건을 만들고 물결 기호로 통째로 뒤집기
#
# 예상 결과
# 그리고는 72줄 · 또는은 86줄 · 불량이 아닌 행은 180줄

file_path = "data/13_diecasting_shot.csv"

# 이 아래에 풀이를 작성하세요.
import pandas as pd

file_path = "data/13_diecasting_shot.csv"

# * 1. 다이캐스팅 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 2. 비스킷두께 16 이상이고 사이클타임 25 이상인 조건
and_condition = (df["비스킷두께"] >= 16) & (df["사이클타임"] >= 25)

print(df[and_condition].shape[0])

# * 3. 비스킷두께 16 이상이거나 사이클타임 25 이상인 조건
or_condition = (df["비스킷두께"] >= 16) | (df["사이클타임"] >= 25)

print(df[or_condition].shape[0])

# * 4. 품질등급이 불량인 조건 만들기
bad_condition = df["품질등급"] == "불량"

# * 5. 불량 조건을 뒤집어 불량이 아닌 행 출력하기
normal_condition = ~bad_condition

print(df[normal_condition].shape[0])

# ? 3. 목록과 범위로 거르기
print("==============3번==============")
# 목표
# 목록으로 고르기, 범위로 고르기, 글자 일부로 고르기를 각각 적용
#
# 1. 200줄짜리 다이캐스팅 로그를 읽어 변수에 담기
# 2. 품질등급이 주의거나 불량인 샷을 목록 매칭으로 골라 줄 수를 출력
# 3. 비스킷두께가 10 이상 16 이하인 샷을 범위 검사로 골라 줄 수를 출력
# 4. 설비 이름(설비ID)에 A가 들어간 샷과 A라인 1호기(DIE-A-01)만 각각 골라 줄 수를 비교
#
# 예상 결과
# 목록 매칭 38줄 · 범위 검사 117줄 · 글자 포함 111줄 · 정확히 일치 63줄

file_path = "data/13_diecasting_shot.csv"

# 이 아래에 풀이를 작성하세요.
import pandas as pd

file_path = "data/13_diecasting_shot.csv"

# * 1. 다이캐스팅 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 2. 품질등급이 주의 또는 불량인 행 추출
quality_condition = df["품질등급"].isin(["주의", "불량"])

print(df[quality_condition].shape[0])

# * 3. 비스킷두께가 10 이상 16 이하인 행 추출
thickness_condition = df["비스킷두께"].between(10, 16)

print(df[thickness_condition].shape[0])

# * 4. 설비ID에 A가 포함된 행 추출
contains_condition = df["설비ID"].str.contains("A", na=False)

print(df[contains_condition].shape[0])

# * 5. 설비ID가 DIE-A-01과 정확히 일치하는 행 추출
exact_condition = df["설비ID"] == "DIE-A-01"

print(df[exact_condition].shape[0])

# ? 4. 위험한 순서로 줄 세우기
print("==============4번==============")
# 목표
# 비스킷두께가 큰 순서로 줄을 세우고 상위 몇 줄만 뽑아 확인
#
# 1. 200줄짜리 다이캐스팅 로그를 읽어 변수에 담기
# 2. 비스킷두께가 큰 순서로 줄을 세워 상위 5줄만 출력(동점은 원래 순서 유지)
# 3. 품질등급을 오름차순(가나다순)으로, 등급이 같으면 사이클타임이 큰 순서로 세워 상위 5줄을 출력
# 4. 정렬한 뒤 원본의 앞 5줄이 그대로인지 확인
#
# 예상 결과
# 비스킷두께 기준 상위 5줄의 샷 번호는 198 192 43 171 197 · 원본은 그대로 유지

file_path = "data/13_diecasting_shot.csv"

# 이 아래에 풀이를 작성하세요.
import pandas as pd

file_path = "data/13_diecasting_shot.csv"

# * 1. 다이캐스팅 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 원본의 앞 5행 저장하기
original_head = df.head(5).copy()

# * 2. 비스킷두께가 큰 순서로 정렬하기
# * 동점인 경우 기존 순서 유지하기
sorted_thickness = df.sort_values("비스킷두께", ascending=False, kind="stable")

print(sorted_thickness.head(5))

# * 3. 품질등급은 오름차순, 사이클타임은 내림차순으로 정렬하기
sorted_quality = df.sort_values(["품질등급", "사이클타임"], ascending=[True, False])

print(sorted_quality.head(5))

# * 4. 정렬 후 원본의 앞 5행 출력하기
print(df.head(5))

# * 원본의 앞 5행이 그대로인지 확인하기
print(original_head.equals(df.head(5)))

# ? 5. 조건과 정렬로 리포트 만들기
print("==============5번==============")
# 목표
# 양품이 아니면서 비스킷두께가 16 이상인 샷을 위험한 순서로 정리
#
# 1. 200줄짜리 다이캐스팅 로그를 읽어 변수에 담기
# 2. 양품이 아니고 비스킷두께가 16 이상인 조건을 그리고로 묶어 걸러내기
# 3. 걸러낸 결과를 비스킷두께가 큰 순서로 줄 세우기
# 4. 설비 이름(설비ID)과 비스킷두께, 품질등급 세 칸만 남겨 상위 5줄을 출력
#
# 예상 결과
# 걸러진 샷 25줄 · 맨 위는 샷 198 · 비스킷두께 27.0 · 불량

file_path = "data/13_diecasting_shot.csv"

# 이 아래에 풀이를 작성하세요.
import pandas as pd

file_path = "data/13_diecasting_shot.csv"

# * 1. 다이캐스팅 CSV 파일 불러오기
df = pd.read_csv(file_path, encoding="utf-8")

# * 2. 양품이 아니고 비스킷두께가 16 이상인 조건 만들기
condition = (df["품질등급"] != "양품") & (df["비스킷두께"] >= 16)

# * 조건을 만족하는 행 추출하기
filtered = df[condition]

# * 조건을 만족하는 행의 개수 출력하기
print(filtered.shape[0])

# * 3. 비스킷두께가 큰 순서로 정렬하기
sorted_df = filtered.sort_values("비스킷두께", ascending=False, kind="stable")

# * 4. 필요한 세 열만 선택하기
report = sorted_df[["설비ID", "비스킷두께", "품질등급"]]

# * 상위 5행 출력하기
print(report.head(5))

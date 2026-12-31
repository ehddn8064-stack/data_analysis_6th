import pandas as pd

log = pd.read_csv("data/13_diecasting_shot.csv")
master = pd.read_csv("data/13_diecasting_master.csv")

three = log.head(3)[["샷", "설비ID", "비스킷두께"]]

# 기본적인 merge 사용법
print(three.merge(master, on="설비ID"))

# how 인자 케이스 분류
print(log.merge(master, on="설비ID", how="inner").shape)
print(log.merge(master, on="설비ID", how="left").shape)
print(log.merge(master, on="설비ID", how="right").shape)
print(log.merge(master, on="설비ID", how="outer").shape)

# ? 1. 로그에 설비 정보 붙이기

print("==============1번==============")
# 목표
# 로그에 없던 라인·도입연도를 대장에서 가져와 옆에 붙이기
#
# 1. 주조 로그 파일과 설비 대장 파일을 각각 읽어 크기를 출력
# 2. 두 표의 칸 이름을 나란히 출력해 공통으로 있는 칸을 찾기
# 3. 그 칸을 기준으로 두 표를 합치고 크기를 출력
# 4. 합친 표의 앞 두 줄에서 라인 칸이 채워졌는지 눈으로 확인
#
# 예상 결과
# 로그 200줄 8칸 · 대장 5줄 5칸 · 합친 표는 185줄 12칸

log_path = "data/13_diecasting_shot.csv"
master_path = "data/13_diecasting_master.csv"

# 이 아래에 풀이를 작성하세요.
import pandas as pd

log_path = "data/13_diecasting_shot.csv"
master_path = "data/13_diecasting_master.csv"

# * 1. 주조 로그와 설비 대장 파일 불러오기
log = pd.read_csv(log_path, encoding="utf-8")
master = pd.read_csv(master_path, encoding="utf-8")

# * 두 데이터의 크기 출력하기
print(log.shape)
print(master.shape)

# * 2. 두 데이터의 열 이름 확인하기
print(log.columns.tolist())
print(master.columns.tolist())

# * 공통으로 존재하는 열 이름 확인하기
print(log.columns.intersection(master.columns).tolist())

# * 3. 설비ID를 기준으로 두 데이터 합치기
merged = log.merge(master, on="설비ID", how="inner")

# * 합친 데이터의 크기 출력하기
print(merged.shape)

# * 4. 합친 데이터의 앞 2행 출력하기
print(merged.head(2).to_string())

# ? 2. 합친 뒤 행 수로 검산하기
print("==============2번==============")
# 목표
# 두 가지 how의 행 수를 비교하고 원인 설비를 찾아내기
#
# 1. 로그와 대장을 읽어 로그를 왼쪽 표로 두고 기본 방식으로 합친 뒤 줄 수를 적기
# 2. 왼쪽 표를 다 남기는 방식으로 다시 합쳐 줄 수를 적기
# 3. 두 결과의 줄 수 차이를 계산하고, 그만큼이 어디로 갔는지 말해 보기
# 4. 왼쪽을 다 남긴 표에서 라인 칸이 빈 줄만 골라 설비 이름(설비ID)과 줄 수를 확인
#
# 예상 결과
# 기본 185줄 · 왼쪽 전부 200줄 · 차이 15줄 · 빈 칸인 줄은 전부 DIE-C-01

log_path = "data/13_diecasting_shot.csv"
master_path = "data/13_diecasting_master.csv"

# 이 아래에 풀이를 작성하세요.
import pandas as pd

log_path = "data/13_diecasting_shot.csv"
master_path = "data/13_diecasting_master.csv"

# * 1. 주조 로그와 설비 대장 파일 불러오기
log = pd.read_csv(log_path, encoding="utf-8")
master = pd.read_csv(master_path, encoding="utf-8")

# * 기본 방식(inner)으로 두 데이터 합치기
inner_merged = log.merge(master, on="설비ID", how="inner")
inner_count = inner_merged.shape[0]
print(inner_count)

# * 2. 왼쪽 데이터를 모두 유지하는 방식(left)으로 합치기
left_merged = log.merge(master, on="설비ID", how="left")
left_count = left_merged.shape[0]
print(left_count)

# * 3. 두 결과의 행 수 차이 계산하기
difference = left_count - inner_count
print(difference)

# * 4. 라인 열이 비어 있는 행 추출하기
missing_condition = left_merged["라인"].isna()
missing = left_merged[missing_condition]

# * 라인 정보가 없는 설비ID와 행 수 출력하기
print(missing["설비ID"].unique())
print(missing.shape[0])

# ? 3. 합쳐서 라인별로 보기
print("==============3번==============")
# 목표
# 라인 정보를 붙인 뒤 양품이 아닌 샷을 위험한 순서로 정리
#
# 1. 로그와 대장을 왼쪽 표가 다 남도록 합치기
# 2. 라인이 비어 있는 줄을 걸러내고 남은 줄 수를 확인
# 3. 남은 표에서 품질등급이 양품이 아닌 줄만 고르기
# 4. 비스킷두께가 큰 순서로 세워 샷·설비ID·라인·비스킷두께·품질등급만 상위 5줄 출력
#
# 예상 결과
# 라인이 붙은 줄 185 · 양품 아닌 줄 34 · 맨 위는 샷 198 · A라인 · 27.0 · 불량

log_path = "data/13_diecasting_shot.csv"
master_path = "data/13_diecasting_master.csv"

# 이 아래에 풀이를 작성하세요.
import pandas as pd

log_path = "data/13_diecasting_shot.csv"
master_path = "data/13_diecasting_master.csv"

# * 주조 로그와 설비 대장 파일 불러오기
log = pd.read_csv(log_path, encoding="utf-8")
master = pd.read_csv(master_path, encoding="utf-8")

# * 1. 왼쪽 표의 모든 행을 유지하면서 합치기
merged = log.merge(master, on="설비ID", how="left")

# * 2. 라인이 비어 있지 않은 행만 추출하기
line_condition = merged["라인"].notna()
line_filtered = merged[line_condition]

# * 라인 정보가 있는 행의 개수 출력하기
print(line_filtered.shape[0])

# * 3. 품질등급이 양품이 아닌 행만 추출하기
quality_condition = line_filtered["품질등급"] != "양품"
quality_filtered = line_filtered[quality_condition]

# * 양품이 아닌 행의 개수 출력하기
print(quality_filtered.shape[0])

# * 4. 비스킷두께가 큰 순서로 정렬하기
sorted_df = quality_filtered.sort_values("비스킷두께", ascending=False, kind="stable")

# * 필요한 다섯 개의 열만 선택하기
report = sorted_df[["샷", "설비ID", "라인", "비스킷두께", "품질등급"]]

# * 상위 5행 출력하기
print(report.head(5).to_string(index=False, justify="left"))

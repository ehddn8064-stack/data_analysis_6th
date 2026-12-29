import numpy as np

# 비어있는 값을 nan으로 처리한 후 배열로 만들어서 반환
ct = np.genfromtxt(
    "data/11_diecasting_series.csv",
    delimiter=",",
    skip_header=1,
    usecols=1,
    encoding="utf-8",
)

print(ct)

# fancy indexing
vib = np.array([2.1, 2.3, 2.0, 5.8])
pick = np.array([0, 3])
print(vib[pick])

# sort, argsort
print(np.sort(vib))
print(np.argsort(vib))

# diff
change = np.diff(vib)
print(change)
print(vib.size, change.size)

# clip
pres = np.array([4.5, 9999, 4.6, -1])
fixed = np.clip(pres, 0, 10)
print(fixed)

# ? 1. 최대 사이클타임 시점 찾기
print("==============1번==============")
# 1. CSV에서 시점과 사이클타임 열을 각각 1차원 배열로 불러오세요.
# 2. 사이클타임이 가장 긴 샷의 배열 인덱스를 찾으세요.
# 3. 그 인덱스로 시점 배열에서 실제 사이클 번호를 찾으세요.
# 4. 같은 인덱스로 사이클타임 배열에서 걸린 시간을 꺼내세요.
# 5. 사이클 번호와 사이클타임을 한 줄에 출력하고 다른 샷과 비교하세요.
#
# 예상 결과
# 50 6170.0

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_diecasting_series.csv"  # 파일 경로

# * 시점 배열 불러오기
shot = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=0,
    encoding="utf-8",
)

# * 사이클타임 배열 불러오기
ct = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=1,
    encoding="utf-8",
)

# * 사이클타임이 가장 긴 값의 인덱스 찾기
max_index = np.nanargmax(ct)  # 최대 사이클타임 인덱스

# * 해당 인덱스의 실제 사이클 번호 찾기
max_shot = shot[max_index]  # 사이클 번호

# * 해당 인덱스의 사이클타임 찾기
max_ct = ct[max_index]  # 최대 사이클타임

# * 결과 출력
print(int(max_shot), max_ct)

# ? 2. 사이클타임 급변 구간 찾기
print("==============2번==============")
# 1. CSV에서 시점과 사이클타임 열을 불러오세요.
# 2. 연속한 두 샷마다 뒤 샷의 사이클타임에서 앞 샷의 사이클타임을 빼세요.
# 3. 시간이 늘어난 구간과 줄어든 구간을 함께 비교하도록 차이의 절댓값을 구하세요.
# 4. 절댓값이 가장 큰 구간의 인덱스를 찾으세요.
# 5. 구간의 시작과 끝에 해당하는 사이클 번호, 변화량의 절댓값을 차례로 출력하세요.
#    변화량은 초 단위로 소수 첫째 자리까지 표시하세요.
#
# 예상 결과
# 49 50 6133.9

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_diecasting_series.csv"  # 파일 경로

# * 시점 배열 불러오기
shot = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=0,
    encoding="utf-8",
)

# * 사이클타임 배열 불러오기
ct = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=1,
    encoding="utf-8",
)

# * 연속한 두 사이클타임의 차이 구하기
change = np.diff(ct)  # 변화량

# * 변화량의 절댓값 구하기
abs_change = np.abs(change)  # 절대 변화량

# * 절대 변화량이 가장 큰 인덱스 찾기
max_index = np.nanargmax(abs_change)  # 최대 변화량 인덱스

# * 구간의 시작과 끝 사이클 번호 찾기
start_shot = shot[max_index]  # 시작 사이클 번호
end_shot = shot[max_index + 1]  # 끝 사이클 번호

# * 최대 변화량 구하기
max_change = abs_change[max_index]  # 최대 변화량

# * 결과 출력
print(int(start_shot), int(end_shot), f"{max_change:.1f}")

# ? 3. 측정 오류값 범위 안으로 보정하기
print("==============3번==============")
# 1. CSV에서 실린더압력 열을 불러오세요.
# 2. 배열의 첫 번째 값만 9999로 바꿔 측정 오류를 재현하세요. 원본 CSV는 유지하세요.
# 3. 오류가 섞인 배열의 평균을 출력하세요.
# 4. 100 미만인 값은 100으로, 300 초과인 값은 300으로 바꾸세요. 나머지는 유지하세요.
# 5. 보정한 배열의 평균을 출력하고 보정 전과 비교하세요. 두 평균은 소수 첫째 자리까지 표시하세요.
#
# 예상 결과
# 421.5
# 227.5

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_diecasting_series.csv"  # 파일 경로

# * 실린더압력 배열 불러오기
pres = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=2,
    encoding="utf-8",
)

# * 첫 번째 값을 9999로 변경하여 측정 오류 재현
pres[0] = 9999

# * 보정 전 평균 구하기
before_mean = np.nanmean(pres)  # 보정 전 평균

# * 실린더압력을 100 이상 300 이하로 보정
fixed = np.clip(pres, 100, 300)  # 보정된 압력 배열

# * 보정 후 평균 구하기
after_mean = np.nanmean(fixed)  # 보정 후 평균

# * 결과 출력
print(f"{before_mean:.1f}")
print(f"{after_mean:.1f}")
# ? 4. 상태를 세 단계로 나누어 세기
print("==============4번==============")
# 1. CSV에서 사이클타임 열을 불러오세요.
# 2. 샷마다 다음 기준에 따라 상태 번호를 부여하세요.
#    0 정상    50초 미만
#    1 경고    50초 이상 1000초 미만
#    2 잼      1000초 이상
# 3. 정상, 경고, 잼 순서로 각 상태의 건수를 세세요.
# 4. 상태별 건수를 전체 샷 수로 나누어 비율을 구하세요.
# 5. 건수 배열과 비율 배열을 한 줄씩 출력하세요. 경고와 잼을 합친 비율도 확인하세요.
#
# 예상 결과
# [46  2  2]
# [0.92 0.04 0.04]

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_diecasting_series.csv"  # 파일 경로

# * 사이클타임 배열 불러오기
ct = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=1,
    encoding="utf-8",
)

# * 사이클타임에 따라 상태 번호 부여
# 정상: 0, 경고: 1, 잼: 2
status = np.where(ct >= 1000, 2, np.where(ct >= 50, 1, 0))

# * 상태별 건수 구하기
counts = np.bincount(status, minlength=3)  # 상태별 건수

# * 전체 샷 수 대비 상태별 비율 구하기
ratios = counts / ct.size  # 상태별 비율

# * 경고와 잼을 합친 비율 구하기
warning_ratio = ratios[1] + ratios[2]  # 경고 이상 비율

# * 결과 출력
print(counts)
print(np.round(ratios, 2))

# * 경고 이상 비율 확인
# print(f"경고 이상 비율: {warning_ratio * 100:.1f}%")

# ? 5. 다중 센서 행렬 만들고 구간 잘라내기
print("==============5번==============")
# 1. CSV에서 사이클타임, 실린더압력, 주조압력, 형체력 열을 각각 불러오세요.
# 2. 위 순서대로 배열을 위아래로 쌓으세요. 한 행은 센서 하나, 한 열은 한 시점을 나타냅니다.
# 3. 전체 배열의 형태를 출력하세요.
# 4. 네 센서 모두에 대해 마지막 10개 사이클에 해당하는 구간만 추출하세요.
# 5. 추출한 배열의 형태를 출력하고 행 수는 그대로인지, 열 수만 줄었는지 확인하세요.
#
# 예상 결과
# (4, 50)
# (4, 10)

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_diecasting_series.csv"  # 파일 경로

# * 사이클타임 불러오기
ct = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=1,
    encoding="utf-8",
)

# * 실린더압력 불러오기
cylinder = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=2,
    encoding="utf-8",
)

# * 주조압력 불러오기
casting = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=3,
    encoding="utf-8",
)

# * 형체력 불러오기
clamping = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=4,
    encoding="utf-8",
)

# * 네 센서 배열을 위아래로 쌓기
data = np.vstack((ct, cylinder, casting, clamping))

# * 전체 배열의 형태 출력
print(data.shape)

# * 모든 센서의 마지막 10개 사이클 추출
recent = data[:, -10:]

# * 추출한 배열의 형태 출력
print(recent.shape)

# ? 6. 이상 시점 한 번에 정리하기
print("==============6번==============")
# 1. 원본 CSV에서 시점, 사이클타임, 실린더압력 열을 다시 불러오세요.
# 2. 사이클타임이 가장 긴 샷의 번호와 사이클타임을 출력하세요.
# 3. 연속한 두 샷의 사이클타임 차이가 절댓값 기준으로 가장 큰 구간을 찾으세요.
#    구간의 시작 번호와 끝 번호를 출력하세요.
# 4. 사이클타임이 50초 이상이거나 실린더압력이 150 미만이면 경고로 분류하세요.
#    두 조건을 모두 만족한 샷은 한 번만 세고, 전체 샷 중 경고 비율을 출력하세요.
# 5. 사이클타임이 가장 긴 샷 3개의 번호를 사이클타임이 긴 순서대로 출력하세요.
#
# 예상 결과
# 50 6170.0
# 49 50
# 0.12
# [50 48 43]

file_path = "data/11_diecasting_series.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_diecasting_series.csv"  # 파일 경로

# * 1. 시점, 사이클타임, 실린더압력 불러오기
shot, ct, pres = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=(0, 1, 2),
    encoding="utf-8",
    unpack=True,
)

# * 2. 사이클타임이 가장 긴 샷의 번호와 시간 찾기
max_index = np.nanargmax(ct)  # 최대 사이클타임 인덱스
max_shot = shot[max_index]  # 최대 사이클 번호
max_ct = ct[max_index]  # 최대 사이클타임

print(int(max_shot), max_ct)

# * 3. 사이클타임 변화량이 가장 큰 구간 찾기
change = np.diff(ct)  # 사이클타임 변화량
abs_change = np.abs(change)  # 변화량의 절댓값
change_index = np.nanargmax(abs_change)  # 최대 변화량 인덱스

start_shot = shot[change_index]  # 시작 사이클 번호
end_shot = shot[change_index + 1]  # 끝 사이클 번호

print(int(start_shot), int(end_shot))

# * 4. 경고 조건에 해당하는 시점과 비율 구하기
warning = (ct >= 50) | (pres < 150)  # 경고 조건
warning_ratio = warning.mean()  # 경고 비율

print(round(warning_ratio, 2))

# * 5. 사이클타임이 가장 긴 상위 3개 시점 찾기
valid_index = np.where(~np.isnan(ct))[0]  # 결측값이 없는 인덱스
sort_index = valid_index[np.argsort(ct[valid_index])]  # 오름차순 정렬 인덱스
top_index = sort_index[-3:][::-1]  # 상위 3개 인덱스
top_shots = shot[top_index].astype(int)  # 상위 3개 사이클 번호

print(top_shots)

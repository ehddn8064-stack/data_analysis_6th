import numpy as np

temp = np.array([70.1, np.nan, 71.2, np.nan])

# isnan() 결측값이 있는 위치를 True로 표시
print(np.isnan(temp))  # -> bool 배열

# nanmean, nanstd
print(np.mean(temp), np.std(temp))  # 배열에 nan이 포함되어 있으면 nan 반환
print(np.nanmean(temp), np.nanstd(temp))  # nan이 있어도 무시하고 통계 계산

# 백분위수(percentile)를 이용한 사분위수(quartile) 표현
vib = np.array([2.0, 2.2, 2.5, 2.8, 3.0, 6.5])

q1 = round(float(np.percentile(vib, 25)), 2)  # 1사분위
q2 = round(float(np.percentile(vib, 50)), 2)  # 2사분위
q3 = round(float(np.percentile(vib, 75)), 2)  # 3사분위

print(q1, q2, q3)

iqr = q3 - q1  # * InterQuartile Range

# iqr을 이용해 이상치 "후보" 기준 설정하기
upper = q3 + (1.5 * iqr)
lower = q1 - (1.5 * iqr)

error_cand = vib[(vib > upper) | (vib < lower)]
print(error_cand)  # [6.5]

# z-score = (값 - 평균) / 표준편차
m = np.mean(vib)
s = np.std(vib)

z = (vib - m) / s
print(z)
print(vib[np.abs(z) > 2])  # 표준편차 2배 범위 밖에 있는 값 [6.5]

# 시그마 규칙을 이용한 이상값 후보 선정
upper = m + 2 * s
lower = m - 2 * s

print(vib[(vib > upper) | (vib < lower)])

vib = np.array([2.0, 2.1, 2.0, 5.0, 5.2, 5.1])
print(vib - np.mean(vib))

# 누적합 구하기
cs = np.cumsum(vib - np.mean(vib))
print(np.round(cs, 2))  # [-1.57 -3.03 -4.6 -3.17 -1.53 0.]

# z-score를 이용한 종합 이상 점수 구하기
data = np.genfromtxt(
    "data/11_hydraulic_cooler.csv",
    delimiter=",",
    skip_header=1,
    encoding="utf-8",
)

m = np.nanmean(data, axis=1, keepdims=True)
s = np.nanstd(data, axis=1, keepdims=True)

z = np.abs((data - m) / s)
print(z)

score = np.sum(z, axis=0)
print(np.argmax(score))

# ? 1. 결측 확인하고 결측 제외 통계 내기
print("==============1번==============")
# 1. CSV에서 진동 열만 불러오세요. 빈칸은 NaN으로 처리하세요.
# 2. 진동값이 누락된 사이클 수를 세세요.
# 3. 결측 건수를 전체 사이클 수로 나누어 결측 비율을 구하세요.
# 4. 결측값을 제외한 나머지 진동값의 평균을 구하세요.
# 5. 결측 건수, 결측 비율, 결측 제외 평균, 일반 평균을 한 줄씩 출력하세요.
#    비율은 소수 둘째 자리, 결측 제외 평균은 소수 셋째 자리까지 표시하세요.
#    두 평균이 어떻게 다른지 확인하세요.
#
# 예상 결과
# 6
# 0.12
# 0.566
# nan

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_hydraulic_cooler.csv"  # 파일 경로

# * 1. 진동 열의 인덱스 확인하기
with open(file_path, "r", encoding="utf-8-sig") as f:
    header = f.readline().strip().split(",")

for index, name in enumerate(header):
    if "진동" in name:
        vib_index = index
        break
else:
    raise ValueError("진동 열을 찾을 수 없습니다.")

# * 2. 진동 열 불러오기
vib = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=vib_index,
    encoding="utf-8-sig",
)

# * 3. 결측 건수와 결측 비율 구하기
missing_count = np.isnan(vib).sum()  # 결측 건수
missing_ratio = missing_count / vib.size  # 결측 비율

# * 4. 결측 제외 평균과 일반 평균 구하기
valid_mean = np.nanmean(vib)  # 결측 제외 평균
normal_mean = np.mean(vib)  # 일반 평균

# * 5. 결과 출력하기
print(missing_count)
print(f"{missing_ratio:.2f}")
print(f"{valid_mean:.3f}")
print(normal_mean)

# ? 2. IQR로 이상치 찾기
print("==============2번==============")
# 1. CSV에서 온도 열만 불러오세요.
# 2. 온도의 25백분위수(Q1)와 75백분위수(Q3)를 한 번에 구하세요.
# 3. 사분위범위(IQR)는 Q3에서 Q1을 뺀 값입니다. Q3에 IQR의 1.5배를 더해 상한을 구하세요.
# 4. 상한을 초과한 온도만 측정 순서대로 골라내세요. 같은 값도 측정 횟수만큼 남기세요.
# 5. 상한, 상한을 초과한 온도 배열, 해당 건수를 차례로 출력하세요.
#    상한은 출력할 때만 소수 둘째 자리까지 반올림하세요.
#
# 예상 결과
# 37.5
# [38.9 57.8 57.8 57.8 57.9]
# 5

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_hydraulic_cooler.csv"  # 파일 경로

# * 1. 온도 열 불러오기
temp = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=1,
    encoding="utf-8",
)

# * 2. 제1사분위수와 제3사분위수 구하기
q1, q3 = np.percentile(temp, [25, 75])

# * 3. 사분위범위와 이상치 상한 구하기
iqr = q3 - q1  # 사분위범위
upper = q3 + (1.5 * iqr)  # 이상치 상한

# * 4. 상한을 초과한 온도만 추출하기
error_cand = temp[temp > upper]  # 이상치 후보

# * 5. 상한, 이상치 배열, 이상치 건수 출력하기
print(round(float(upper), 2))
print(error_cand)
print(error_cand.size)

# ? 3. z-score로 이상 시점 찾기
print("==============3번==============")
# 1. CSV에서 시점과 온도 열을 불러오세요.
# 2. 전체 온도의 평균과 표준편차를 구하세요.
# 3. 각 온도에서 평균을 뺀 값을 표준편차로 나누어 z-score를 구하세요.
# 4. z-score의 절댓값이 2를 초과하는 사이클 번호를 출력하세요.
# 5. 전체 z-score의 절댓값 중 가장 큰 값을 소수 둘째 자리까지 출력하세요.
#
# 예상 결과
# [47 48 49 50]
# 3.39

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_hydraulic_cooler.csv"  # 파일 경로

# * 1. 시점과 온도 열 불러오기
shot, temp = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=(0, 1),
    encoding="utf-8",
    unpack=True,
)

# * 2. 온도의 평균과 표준편차 구하기
m = np.mean(temp)  # 평균
s = np.std(temp)  # 표준편차

# * 3. z-score 구하기
z = (temp - m) / s  # 표준점수

# * 4. z-score의 절댓값이 2를 초과하는 사이클 번호 찾기
error_shot = shot[np.abs(z) > 2]  # 이상 사이클 번호

print(error_shot.astype(int))

# * 5. z-score 절댓값의 최댓값 출력하기
max_z = np.max(np.abs(z))  # 최대 절대 표준점수

print(f"{max_z:.2f}")

# ? 4. 3시그마 경보 판정하기
print("==============4번==============")
# 1. CSV에서 시점과 온도 열을 불러오세요.
# 2. 전체 온도의 평균과 표준편차를 구하세요.
# 3. 평균에 표준편차의 3배를 더해 3시그마 상한을 구하세요.
# 4. 온도가 상한을 초과한 사이클 번호를 찾으세요.
# 5. 상한은 소수 둘째 자리까지 출력하고 다음 줄에 사이클 번호를 출력하세요.
#    실습 3에서 찾은 사이클과 비교하세요.
#
# 예상 결과
# 55.58
# [47 48 49 50]

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_hydraulic_cooler.csv"  # 파일 경로

# * 1. 시점과 온도 열 불러오기
shot, temp = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=(0, 1),
    encoding="utf-8",
    unpack=True,
)

# * 2. 온도의 평균과 표준편차 구하기
m = np.mean(temp)  # 평균
s = np.std(temp)  # 표준편차

# * 3. 3시그마 상한 구하기
upper = m + (3 * s)  # 경보 상한

# * 4. 상한을 초과한 사이클 번호 찾기
warning_shot = shot[temp > upper]  # 경보 사이클 번호

# * 5. 상한과 경보 사이클 번호 출력하기
print(f"{upper:.2f}")
print(warning_shot.astype(int))

# ? 5. 센서 간 상관관계 확인하기
print("==============5번==============")
# 1. CSV에서 온도와 냉각효율 열을 불러오세요.
# 2. 두 센서의 측정값으로 피어슨 상관계수 행렬을 구하세요.
# 3. 행렬에서 온도와 냉각효율 사이의 상관계수 하나를 꺼내세요.
# 4. 상관계수를 소수 둘째 자리까지 출력하세요.
# 5. 부호와 절댓값을 바탕으로 두 센서 사이의 선형 관계가 어느 방향으로 얼마나 강한지 설명하세요.
#
# 예상 결과
# -0.99

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_hydraulic_cooler.csv"  # 파일 경로

# * 1. 온도와 냉각효율 열 불러오기
temp, efficiency = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=(1, 3),
    encoding="utf-8",
    unpack=True,
)

# * 2. 피어슨 상관계수 행렬 구하기
corr = np.corrcoef(temp, efficiency)  # 상관계수 행렬

# * 3. 온도와 냉각효율 사이의 상관계수 꺼내기
result = corr[0, 1]  # 상관계수

# * 4. 소수 둘째 자리까지 출력하기
print(f"{result:.2f}")

# ? 6. 센서별 통계 한 번에 구하기
print("==============6번==============")
# 1. CSV에서 온도, 진동, 냉각효율, 냉각출력 열을 불러오세요.
# 2. 위 순서대로 센서별 배열을 쌓아 형태를 출력하세요. 행은 센서, 열은 시점입니다.
# 3. 센서별로 결측값을 제외한 평균을 한 번에 구하세요.
# 4. 같은 방향으로 결측값을 제외한 표준편차도 한 번에 구하세요.
# 5. 평균과 표준편차를 소수 첫째 자리까지 반올림해 한 줄씩 출력하세요.
#    두 배열에 각각 센서 4개의 결과가 담겼는지 확인하세요.
#
# 예상 결과
# (4, 50)
# [37.7  0.6 44.7 57.7]
# [6.  0.1 7.6 1.6]

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_hydraulic_cooler.csv"  # 파일 경로

# * 1. 온도, 진동, 냉각효율, 냉각출력 열 불러오기
temp, vib, efficiency, output = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=(1, 2, 3, 4),
    encoding="utf-8",
    unpack=True,
)

# * 2. 센서별 배열을 위아래로 쌓기
data = np.vstack([temp, vib, efficiency, output])
print(data.shape)

# * 3. 결측값을 제외한 센서별 평균 구하기
m = np.nanmean(data, axis=1)  # 평균

# * 4. 결측값을 제외한 센서별 표준편차 구하기
s = np.nanstd(data, axis=1)  # 표준편차

# * 5. 소수 첫째 자리까지 반올림하여 출력하기
print(np.round(m, 1))
print(np.round(s, 1))

# ? 7. 변화 시작 시점 찾기
print("==============7번==============")
# 1. CSV에서 시점과 온도 열을 불러오세요.
# 2. 전체 온도의 평균을 구하세요.
# 3. 각 온도에서 전체 평균을 뺀 뒤, 이 편차를 첫 사이클부터 순서대로 누적해 더하세요.
# 4. 누적합이 가장 작은 사이클의 번호와 누적합을 한 줄에 출력하세요.
#    누적합은 소수 첫째 자리까지 표시하세요.
# 5. 누적합 최저점 바로 다음 사이클을 온도 상승의 시작 후보로 보세요.
#    이 후보와 실습 3, 4에서 처음 경보가 발생한 사이클을 비교하세요.
#
# 예상 결과
# 45 -81.7
#
# 비교할 시점은 누적합 최저점 45번, 변화 시작 후보 46번, 첫 경보 47번입니다.

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_hydraulic_cooler.csv"  # 파일 경로

# * 1. 시점과 온도 열 불러오기
shot, temp = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=(0, 1),
    encoding="utf-8",
    unpack=True,
)

# * 2. 전체 온도의 평균 구하기
m = np.mean(temp)  # 평균

# * 3. 각 온도에서 평균을 뺀 뒤 누적합 구하기
deviation = temp - m  # 편차
cs = np.cumsum(deviation)  # 누적합

# * 4. 누적합이 가장 작은 위치 찾기
min_index = np.argmin(cs)  # 최저점 인덱스
min_shot = int(shot[min_index])  # 최저점 사이클 번호
min_cs = cs[min_index]  # 최소 누적합

print(min_shot, f"{min_cs:.1f}")

# * 5. 변화 시작 후보와 첫 경보 시점 확인하기
change_shot = int(shot[min_index + 1])  # 변화 시작 후보

# 누적합 최저점: 45번
# 변화 시작 후보: 46번
# 실습 3, 4의 첫 경보: 47번

# ? 8. 종합 이상 점수로 정비 우선순위 정하기
print("==============8번==============")
# 1. CSV에서 시점, 온도, 냉각효율, 상태 열을 불러오세요. 상태 0은 정상, 1은 고장 임박입니다.
# 2. 온도와 냉각효율의 z-score를 센서별로 구하고 각각 절댓값을 취하세요.
# 3. 같은 시점의 두 절댓값을 더해 종합 이상 점수를 구하세요.
#    최고 점수의 사이클 번호와 점수를 출력하세요. 점수는 소수 둘째 자리까지 표시하세요.
# 4. 온도가 높은 순으로 상위 3개 사이클 번호를 출력하세요.
#    온도가 같으면 더 최근의 사이클을 우선하세요.
# 5. 상태가 1인 사이클 번호를 시간순으로 출력하세요. 최고 점수를 받은 사이클과
#    온도 상위 3개 사이클이 각각 이 구간에 포함되는지 확인하세요.
#
# 예상 결과
# 50 6.77
# [50 49 48]
# [47 48 49 50]

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/11_hydraulic_cooler.csv"  # 파일 경로

# * 1. 시점, 온도, 냉각효율, 상태 열 불러오기
shot, temp, efficiency, status = np.genfromtxt(
    file_path,
    delimiter=",",
    skip_header=1,
    usecols=(0, 1, 3, 5),
    encoding="utf-8",
    unpack=True,
)

# * 2. 센서별 z-score의 절댓값 구하기
temp_z = np.abs((temp - np.mean(temp)) / np.std(temp))
efficiency_z = np.abs((efficiency - np.mean(efficiency)) / np.std(efficiency))

# * 3. 종합 이상 점수 구하기
score = temp_z + efficiency_z  # 종합 이상 점수

max_index = np.argmax(score)  # 최고 점수 인덱스
max_shot = int(shot[max_index])  # 최고 점수 사이클 번호

print(max_shot, f"{score[max_index]:.2f}")

# * 4. 온도가 높은 상위 3개 사이클 찾기
# 온도가 같으면 최근 사이클 우선
top_index = np.lexsort((shot, temp))[-3:][::-1]
top_shot = shot[top_index].astype(int)

print(top_shot)

# * 5. 상태가 1인 사이클 번호 찾기
fault_shot = np.sort(shot[status == 1].astype(int))

print(fault_shot)

# * 최고 점수와 온도 상위 3개가 고장 구간에 포함되는지 확인
max_match = np.isin(max_shot, fault_shot)
top_match = np.isin(top_shot, fault_shot).all()

# 최고 점수 사이클 포함 여부: True
# 온도 상위 3개 사이클 포함 여부: True

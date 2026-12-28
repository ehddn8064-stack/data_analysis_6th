import numpy as np

# numpy 인덱싱
# 1차원 인덱시
temp = np.array([70, 72, 71, 95, 73])
print(temp[0])
print(temp[-1])

# vals = 0
# print("====")
# print(vals > 70)
# print(vals < 90)
# print((vals > 70) & (vals < 90))
# print(vals[(vals > 70) & (vals < 90)])

# 합계와 평균
s = np.array([70, 72, 71, 95, 73])
print(s.sum())
print(s.mean())  # 76.2
print(np.median(s))  # 72.0 극단값에 대해 robust하다
print(s.max(), s.min())  # 95 70 값이 분포하는 전체 범위를 파악할 수 있다.
print(s - 76.2)  # [-6.2, -4.2, -5.2, 18.8, -3.2]
print((s - 76.2).sum())
print(round(s.var(), 2))
print(round(s.std(), 2))

stable = np.array([70, 71, 70, 72, 71])
unstable = np.array([60, 85, 65, 95, 70])
print(stable.mean(), unstable.mean())
print(round(stable.std(), 2), round(unstable.std(), 2))

# 넘파이 파일 가져오기
rpm = np.loadtxt(
    "data/10_mct_tool.csv",
    delimiter=",",
    skiprows=1,
    usecols=4,
    encoding="utf-8",
)

print(rpm)

import numpy as np


# * CSV 파일을 불러오는 함수
def read_data(file_path):
    data = np.loadtxt(
        file_path,
        delimiter=",",
        skiprows=1,
        usecols=(1, 4),
        encoding="utf-8",
    )
    return data


# * 평균, 중앙값, 표준편차를 구하는 함수
def get_col_stats(data, col):
    values = data[:, col]  # 지정한 열

    avg = round(values.mean(), 2)  # 평균
    median = round(np.median(values), 2)  # 중앙값
    std = round(values.std(), 2)  # 표준편차

    return avg, median, std


# * 회전수가 2000 이하인 경과초와 회전수를 찾는 함수
def check_low_rpm(data):
    time = data[:, 0]  # 경과초
    rpm = data[:, 1]  # 회전수

    condition = rpm <= 2000  # 저회전 조건

    low_time = time[condition]  # 저속 경과초
    low_rpm = rpm[condition]  # 저속 회전수

    return low_time, low_rpm


# * 데이터 분석 결과를 출력하는 함수
def print_data_summary(data, name):
    avg, median, std = get_col_stats(data, 1)
    low_time, low_rpm = check_low_rpm(data)

    print(name)
    print(f"평균: {avg}, 중앙값: {median}, 표준편차: {std}")

    print("2000 이하 회전수와 해당 경과초")

    for time, rpm in zip(low_time, low_rpm):
        print(f"회전수: {rpm:.0f}, 경과초: {time}초")

    print(f"저회전 개수: {len(low_rpm)}개")


# * CSV 파일 불러오기
mct = read_data("data/10_mct_tool.csv")

# * 분석 결과 출력
print_data_summary(data=mct, name="mct")

# ? 1. 특정 구간 꺼내기
print("==============1번==============")
import numpy as np

rpm = np.array(
    [
        4603,
        4603,
        58,
        4603,
        4603,
        1216,
        4603,
        4603,
        1217,
        4603,
    ]
)  # 회전수 배열

# * 첫 번째 값과 마지막 값 출력
print(rpm[0], rpm[-1])

# * 두 번째 값부터 네 번째 값까지 출력
print(rpm[1:4])

# * 첫 번째 값부터 한 칸씩 건너뛰며 출력
print(rpm[::2])

# ? 2. 한 시점과 한 센서 따로 꺼내기
print("==============2번==============")
import numpy as np

data = np.array(
    [
        [4603, 2],
        [58, 5],
        [1216, 1],
        [4967, 21],
    ]
)  # 회전수와 토크 측정 기록

# * 세 번째 행의 회전수와 토크 출력
print(data[2])

# * 모든 행의 회전수 출력
print(data[:, 0])

# * 모든 행의 토크 출력
print(data[:, 1])

# ? 3. 회전수를 0과 1 사이로 맞추기
print("==============3번==============")
# 10_02 실습 3. 회전수를 0과 1 사이로 맞추기
#
# 1. 아래 배열에는 19~28회의 회전수 10개가 들어 있습니다.
# 2. 이 구간의 최솟값과 최댓값을 각각 구하세요.
# 3. 모든 측정값에서 최솟값을 빼세요.
# 4. 그 결과를 최댓값과 최솟값의 차이로 나누세요.
# 5. 소수 둘째 자리까지 반올림해 출력하고 0과 1이 모두 포함되는지 확인하세요.
#
# 예상 결과
# [1.   1.   0.   1.   1.   0.25 1.   1.   0.26 1.  ]

rpm = np.array(
    [
        4603,
        4603,
        58,
        4603,
        4603,
        1216,
        4603,
        4603,
        1217,
        4603,
    ]
)

# 이 아래에 풀이를 작성하세요.
import numpy as np

rpm = np.array(
    [
        4603,
        4603,
        58,
        4603,
        4603,
        1216,
        4603,
        4603,
        1217,
        4603,
    ]
)  # 회전수 배열

# * 회전수의 최솟값과 최댓값 구하기
min_rpm = np.min(rpm)  # 최소 회전수
max_rpm = np.max(rpm)  # 최대 회전수

# * 모든 측정값에서 최솟값 빼기
difference = rpm - min_rpm  # 최솟값을 뺀 배열

# * 최댓값과 최솟값의 차이로 나누기
normalized = difference / (max_rpm - min_rpm)  # 정규화 배열

# * 소수 둘째 자리까지 반올림하여 출력
print(np.round(normalized, 2))

# ? 4. 저회전 이상 시점 걸러내기
print("==============4번==============")
# 10_02 실습 4. 저회전 이상 시점 걸러내기
#
# 1. 두 배열은 31~40회의 회전수와 전류입니다. 같은 위치의 값은 같은 회차의 기록입니다.
# 2. 회전수가 2000 미만인 시점을 불리언 배열로 나타내세요.
# 3. 회전수가 2000 미만이거나 전류가 25를 초과하는 시점을 다른 불리언 배열로 나타내세요.
# 4. 각 조건에 대해 불리언 배열과 조건을 만족한 시점의 개수를 출력하세요.
# 5. 각 조건을 만족한 시점이 전체 10회에서 차지하는 비율을 백분율로 출력하세요.
#
# 예상 결과
# [False False  True False False False False False False False]
# 1 10.0
# [False False  True False False  True False  True False False]
# 3 30.0
#
# 각 배열 아래의 두 숫자는 차례로 건수와 백분율(%)입니다.

rpm = np.array(
    [
        4603,
        4603,
        1241,
        4603,
        4603,
        3143,
        4603,
        4967,
        4603,
        4987,
    ]
)
amp = np.array(
    [
        18.48,
        18.48,
        36.33,
        15.03,
        19.17,
        46.43,
        17.09,
        40.92,
        18.45,
        20.85,
    ]
)

# 이 아래에 풀이를 작성하세요.
import numpy as np

rpm = np.array(
    [
        4603,
        4603,
        1241,
        4603,
        4603,
        3143,
        4603,
        4967,
        4603,
        4987,
    ]
)  # 회전수 배열

amp = np.array(
    [
        18.48,
        18.48,
        36.33,
        15.03,
        19.17,
        46.43,
        17.09,
        40.92,
        18.45,
        20.85,
    ]
)  # 전류 배열

# * 회전수가 2000 미만인 시점 찾기
low_rpm = rpm < 2000  # 저회전 조건

# * 회전수가 2000 미만이거나 전류가 25를 초과하는 시점 찾기
abnormal = (rpm < 2000) | (amp > 25)  # 저회전 또는 고전류 조건

# * 각 조건을 만족하는 시점의 개수 구하기
low_count = np.sum(low_rpm)  # 저회전 건수
abnormal_count = np.sum(abnormal)  # 이상 건수

# * 전체 측정 횟수에서 차지하는 비율 구하기
low_ratio = low_count / rpm.size * 100  # 저회전 비율
abnormal_ratio = abnormal_count / rpm.size * 100  # 이상 비율

# * 저회전 조건 결과 출력
print(low_rpm)
print(low_count, low_ratio)

# * 저회전 또는 고전류 조건 결과 출력
print(abnormal)
print(abnormal_count, abnormal_ratio)

# ? 5. 조건에 걸린 시점의 개수와 비율 세기
print("==============5번==============")
# 10_02 실습 5. 조건에 걸린 시점의 개수와 비율 세기
#
# 1. 아래 배열에는 1~10회에 측정한 토크가 들어 있습니다.
# 2. 각 토크가 10을 초과하는지 판단해 불리언 배열을 만드세요.
# 3. 불리언 배열의 합으로 조건을 만족한 시점의 개수를 구하세요.
# 4. 같은 배열의 평균으로 전체 10회 중 조건을 만족한 비율을 구하세요.
# 5. 개수와 비율을 차례로 출력하세요. 비율은 0과 1 사이의 값으로 표시하세요.
#    합과 평균을 구할 때 True가 어떤 숫자로 계산되는지 확인하세요.
#
# 예상 결과
# 2
# 0.2

tq = np.array([2, 2, 21, 2, 3, 2, 2, 3, 2, 147])

# 이 아래에 풀이를 작성하세요.
import numpy as np

tq = np.array([2, 2, 21, 2, 3, 2, 2, 3, 2, 147])  # 토크 배열

# * 토크가 10을 초과하는 불리언 배열 생성
high_tq = tq > 10  # 고토크 조건

# * 불리언 배열의 합으로 조건을 만족하는 개수 구하기
count = np.sum(high_tq)  # 조건 충족 건수

# * 불리언 배열의 평균으로 조건을 만족하는 비율 구하기
ratio = np.mean(high_tq)  # 조건 충족 비율

# * 개수와 비율을 차례로 출력
print(count)
print(ratio)

# ? 6. 센서별 평균과 표준편차 구하기
print("==============6번==============")
# 10_02 실습 6. 센서별 평균과 표준편차 구하기
#
# 1. 각 행은 1회, 3회, 10회, 21회 측정 기록입니다. 열 순서는 회전수, 토크입니다.
# 2. 네 번의 측정에 대해 센서별 평균이 나오도록 계산 방향을 지정하세요.
# 3. 같은 방향으로 센서별 표준편차를 구하세요. NumPy 기본값(ddof=0)을 사용하세요.
# 4. 평균과 표준편차를 소수 첫째 자리까지 반올림해 한 줄씩 출력하세요.
# 5. 각 결과에 값이 두 개씩 나오는 이유를 설명하세요.
#
# 예상 결과
# [3315.    43.8]
# [1942.7   60. ]

data = np.array(
    [
        [4603, 2],
        [4967, 21],
        [3632, 147],
        [58, 5],
    ]
)

# 이 아래에 풀이를 작성하세요.
import numpy as np

data = np.array(
    [
        [4603, 2],
        [4967, 21],
        [3632, 147],
        [58, 5],
    ]
)

# * 센서별 평균 구하기
mean = data.mean(axis=0)  # 평균

# * 센서별 표준편차 구하기
std = data.std(axis=0)  # 표준편차

# * 소수 첫째 자리까지 반올림하여 출력
print(np.round(mean, 1))
print(np.round(std, 1))

# ? 7. 파일에서 회전수를 불러와 통계내기
print("==============7번==============")
# 10_02 실습 7. 파일에서 회전수를 불러와 통계 내기
#
# 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 회전수 열만 불러오세요.
# 2. 전체 회전수의 평균을 구하세요.
# 3. 표준편차를 구하세요. NumPy 기본값(ddof=0)을 사용하세요.
# 4. 최솟값과 최댓값을 구하세요.
# 5. 평균, 표준편차, 최솟값과 최댓값을 아래처럼 출력하세요.
#    다른 값에 비해 최솟값이 유난히 작은 이유를 생각해 보세요.
#
# 예상 결과
# 4212.6
# 1144.9
# 58.0 4987.0

file_path = "data/10_mct_tool.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/10_mct_tool.csv"  # 파일 경로

# * CSV 파일에서 회전수 열만 불러오기
rpm = np.loadtxt(
    file_path,
    delimiter=",",
    skiprows=1,
    usecols=4,
    encoding="utf-8",
)

# * 평균, 표준편차, 최솟값, 최댓값 구하기
mean = rpm.mean()  # 평균
std = rpm.std()  # 표준편차
min_value = rpm.min()  # 최솟값
max_value = rpm.max()  # 최댓값

# * 결과 출력
print(round(mean, 1))
print(round(std, 1))
print(min_value, max_value)

# ? 8. 걸러낸 값들만 모아 통계 내기
print("==============8번==============")
# 10_02 실습 8. 걸러낸 값들만 모아 통계 내기
#
# 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 토크 열만 불러오세요.
# 2. 토크가 10을 초과하는 값만 골라내세요.
# 3. 선택한 값을 원래 순서대로 출력하세요.
# 4. 선택한 값의 개수와 평균을 한 줄에 출력하세요.
# 5. 전체 토크의 평균도 출력하고 선택한 값의 평균과 얼마나 차이 나는지 확인하세요.
#
# 예상 결과
# [ 21. 147. 146.  21.]
# 4 83.8
# 10.7
#
# 평균 차이는 반올림 전의 값으로 비교하고, 평균은 출력할 때 소수 첫째 자리까지 표시하세요.

file_path = "data/10_mct_tool.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/10_mct_tool.csv"  # 파일 경로

# * CSV 파일에서 토크 열만 불러오기
tq = np.loadtxt(
    file_path,
    delimiter=",",
    skiprows=1,
    usecols=5,
    encoding="utf-8",
)

# * 토크가 10을 초과하는 값만 추출
selected = tq[tq > 10]  # 선택한 토크값

# * 선택한 값의 개수와 평균 구하기
count = selected.size  # 개수
selected_mean = selected.mean()  # 선택한 값의 평균

# * 전체 토크의 평균 구하기
total_mean = tq.mean()  # 전체 평균

# * 반올림 전의 평균 차이 구하기
difference = selected_mean - total_mean  # 평균 차이

# * 결과 출력
print(selected)
print(count, round(selected_mean, 1))
print(round(total_mean, 1))

# ? 9. 불러오기부터 통계까지 한 흐름으로
print("==============9번==============")
# 10_02 실습 9. 불러오기부터 통계까지 한 흐름으로
#
# 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 회전수와 토크 두 열을 함께 불러오세요.
# 2. 불러온 배열의 형태와 자료형을 한 줄에 출력하세요.
# 3. 회전수 열만 따로 꺼내세요.
# 4. 회전수가 2000 미만인 시점의 회전수만 골라내세요.
# 5. 선택한 시점의 개수와 평균 회전수를 한 줄에 출력하고, 다음 줄에 전체 평균을 출력하세요.
#    두 평균은 소수 첫째 자리까지 표시하세요.
#
# 예상 결과
# (40, 2) float64
# 4 933.0
# 4212.6

file_path = "data/10_mct_tool.csv"

# 이 아래에 풀이를 작성하세요.
import numpy as np

file_path = "data/10_mct_tool.csv"  # 파일 경로

# * CSV 파일에서 회전수와 토크 열 불러오기
data = np.loadtxt(
    file_path,
    delimiter=",",
    skiprows=1,
    usecols=(4, 5),
    encoding="utf-8",
)

# * 배열의 형태와 자료형 출력
print(data.shape, data.dtype)

# * 회전수 열만 추출
rpm = data[:, 0]  # 회전수

# * 회전수가 2000 미만인 값만 추출
selected = rpm[rpm < 2000]  # 저회전 측정값

# * 선택한 값의 개수와 평균 구하기
count = selected.size  # 개수
selected_mean = selected.mean()  # 저회전 평균

# * 전체 회전수 평균 구하기
total_mean = rpm.mean()  # 전체 평균

# * 결과 출력
print(count, round(selected_mean, 1))
print(round(total_mean, 1))

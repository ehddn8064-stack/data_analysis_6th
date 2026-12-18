# range
numbers = range(5)
print(numbers)
print(type(numbers))
print(numbers[0])
print(numbers[-1])

# for문
print("==============for문 시작==============")
for number in range(5):
    print(number)

total = 0
for i in range(1, 6):
    total += i
    print(f"{i}바퀴 째 : {total}")

"""반복문 전 : total : 0
    첫바퀴 : i = 1, total : 1
    두바퀴 : i = 2, total : 3
    tp바퀴 : i = 3, total : 6
    .......
    total : 15"""

rand_nums = [1, 67, 7, 2, 4, 8, 15, 9, 2, 4]

# 조건에 맞는 값 개수 세기
count = 0
for i in rand_nums:
    if i > 5:
        count += 1
print("5보다 큰 숫자 갯수 :", count)  # 5

# 평균 구하기

sum = 0
len_rand_num = len(rand_nums)
for i in rand_nums:
    sum += i
if len_rand_num > 0:  # 분모가 0인 경우의 에러를 방지하기 위한 방어 코드
    print("평균 :", sum / len(rand_nums))

# enumerate() 활용
enum = enumerate(rand_nums)
print(enum)
print(type(enum))

for i, v in enum:
    print(i, v)  # 0 1


# 반복문으로 문자열 채우기
line = ""
for i in rand_nums:
    if i > 5:
        line += "*"
print(line)  # *****

# 구구단 3단 만들기
for dan in range(2, 5):  # 3번 반복
    for i in range(1, 10):  # 9번 반복
        print(f"{dan} x {i} = {dan * i}")
    print("-" * 10)

# ? 1. range로 숫자 흐름 출력하기
print("==============1번==============")
N = int(input("정수를 입력하세요 :"))
for i in range(1, N + 1):
    print(i, end=" ")

print("\n짝수")
for i in range(2, N + 1, 2):
    print(i, end=" ")

print("\n역순")
for i in range(N, 0, -1):
    print(i, end=" ")


# ? 2. 반복으로 1부터 N까지 합계 구하기
print("==============2번==============")
N = int(input("정수를 입력하세요 :"))
합계 = 0
for i in range(1, N + 1):
    합계 += i
print(f"합 : {합계}")

# ? 3. 중첩 반복으로 구구단 출력하기
print("==============3번==============")
for dan in range(2, 10):  # 3번 반복
    for i in range(1, 10):  # 9번 반복
        print(f"{dan} x {i} = {dan * i}", end=" ")
    print("-" * 10)

# ? 4. 기준을 초과하는 값 개수 세기
print("==============4번==============")
측정_횟수 = int(input("측정 횟수를 입력하세요 :"))
초과_개수 = 0
for i in range(1, 측정_횟수 + 1):
    측정값 = float(input(f"{i}번째 측정값을 입력하세요 :"))
    if 측정값 > 80:
        초과_개수 += 1
print(f"({측정_횟수}회 중 {초과_개수}개가 80 초과)초과 개수 : {초과_개수}")

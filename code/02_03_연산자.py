# 산술연산자
print(7 + 10)
print(7 - 10)
print(7 * 10)
print(7 / 10)
print(7 // 10)  # 0 ~ 59=> 0, 60 => 119 => 1, => 분
print(7 % 10)  # 7
print(7**10)  # 282475249

print(1230 // 60)  # 0 ~ 59=> 0, 60 => 119 => 1, => 분
print(1230 % 60)  # 0 ~ 59=> 초

# 산술연산자 우선순위 (수학과 같음)
# 괄호-> *, /.  -> +, -
print(2 + 3 * 4)  # 14
print((2 + 3) * 4)  # 20

# 온도 데이터 평균내서 저장
# 64, 83, 71, 77, 69
# * 연산을 변수에 저장해두면 나중에 편하게 사용할 수 있음
temp_avg = (64 + 83 + 71 + 77 + 69) / 5
print(temp_avg)
abnormal_temp = 100
print(abnormal_temp - temp_avg)

# 복합 할당 연산자
print("====score 변화=====")
score = 100
score += 10  # * score = score + 10과 완전히 같은 코드
print(score)  # 110
score -= 10
print(score)  # 100
score *= 100
print(score)  # 10000
score /= 25
print(score)  # 400.0
score //= 7
print(score)  # 57.0
score %= 5
print(score)  # 2.0

# 문자열 연결
print("안녕" + "하세요" + "!")

# 문자열 반복
print("안녕하세요" * 5)

# 비교연산자
print(5 == 5)  # 같다
print(5 != 5)  # 같지 않다
print(5 > 5)  # 크다 / 결과 : False
print(5 >= 5)  # 작다 / 결과 : True
print(5 <= 5)  # 작거나 같다

print("Apple" == "apple")  # False
print("Apple" != "apple")  # True

# ? 1. 사칙연산 계산기

print("=======1번=======")
a = 17
b = 5
print(a + b)  # 22
print(a - b)  # 12
print(a * b)  # 85
print(a / b)  # 3.4
print(a // b)  # 3
print(a % b)  # 2
print(a**b)  # 1419857

# ? 2. 평균과 도형 게산

print("=======2번=======")
a = 10
b = 20
c = 30
print("평균 :", (a + b + c) / 3)  # 평균 = 20.0
print("넓이 ;", a**2)  # 넓이 = 변 ** 2 = 100
print("부피 :", a * b * c)  # 부피 = 가로 * 세로 * 높이 = 6000

# ? 3. 비교 연산 출력

print("=======3번=======")
print(10 == 10)  # 같다 / 결과 : True
print(10 != 15)  # 다르다 / 결과 : True
print(15 > 25)  # 크다 / 결과 : False
print(25 < 15)  # 작다 / 결과 : False
print(15 >= 25)  # 이상 / 결과 : False
print(15 <= 25)  # 이하 / 결과 : True

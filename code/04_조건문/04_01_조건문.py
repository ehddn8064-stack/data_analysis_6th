# 조건문
temp = 70
if temp > 80:
    print("온도 주의")
    print("점검")
elif temp > 70:
    print("주의")
elif temp > 60:
    print("약간 주의")
elif temp < 20:
    print("저온  주의")
else:
    print("정상")
print("측정 종료")

# temp가 80일 때
# 들여쓰기 0
# => 측정 종료

# 들여쓰기 x
# => 측정 종료

# temp가 81일 때
# 들여쓰기 0
# => 온도 주의
# => 점검

# 들여쓰기 x
# => 측정 종료

status = "WARNING"
match status:
    case "NORMAL":
        print("정상")
    case "WARN" | "WARNING":
        print("주의")
    case _:
        print("미등록")

# 삼향연산자와 if문 비교
temp = 85
status = "위험" if temp > 80 else "정상"
print(status)

if temp > 80:
    status = "위험"
else:
    status = "정상"

# ? 1. 조건 하나로 나이 판정하기
print("==========1번==========")
나이 = int(input("나이를 입력하세요 :"))
if 나이 >= 19:
    print("성인입니다")
else:
    print("미성년자입니다")

# ? 2. 설비 온도 상태 판정하기
print("==========2번==========")
측정_온도 = int(input("온도를 입력하세요 :"))
if 측정_온도 > 80:
    print(f"{측정_온도} -> 위험")
elif 측정_온도 > 60:
    print(f"{측정_온도} -> 주의")
else:
    print(f"{측정_온도} -> 정상")

# ? 3. 경계값 네 개로 판정 검증하기
print("==========3번==========")
측정값 = int(input("측정값을 입력하세요 :"))
print("====바꾸기 전====")
# * 60 => 정상, 61 => 주의, 80 => 주의, 81 => 위험
if 측정값 > 80:
    print("위험")
elif 측정값 > 60:
    print("주의")
else:
    print("정상")
print("====바꾸기 후====")
# * 60 => 정상, 61 => 주의, 80 => 위험, 81 => 위험
if 측정값 >= 80:
    print("위험")
elif 측정값 > 60:
    print("주의")
else:
    print("정상")

# ? 4. 두 조건 모두 만족하는지 검증하기
print("==========4번==========")
입력 = input("아이디와 비밀번호를 입력하세요 :")
아이디, 비밀번호 = 입력.split("/")
아이디 = str(아이디)
비밀번호 = int(비밀번호)
if 아이디 == "admin" and 비밀번호 == 1234:
    print("로그인 성공")
else:
    print("로그인 실패")

# ? 5. 세 값으로 설비 종합 상태 판정하기
print("==========5번==========")
입력 = input("온도, 진동, 전류를 입력하세요 :")
온도, 진동, 전류 = 입력.split("/")
온도 = int(온도)
진동 = float(진동)
전류 = int(전류)
if 온도 > 80 or 진동 > 4.0:
    print("위험 : 즉시 정지")
elif 전류 > 60 and 온도 > 70:
    print("주의 : 부하 점검")
elif 진동 > 2.5:
    print("주의 : 진동 관찰")
else:
    print("정상")

# ? 6. 등급 판정이 어긋나는 입력 찾기
print("==========6번==========")
temp = int(input("온도 :"))
print("====바꾸기 전====")
if temp >= 70:
    print("주의")
elif temp >= 90:
    print("위험")
else:
    print("정상")

print("====바꾸기 후====")
if temp >= 90:  # if temp >= 70:
    print("위험")  # print("주의")
if temp >= 70:  # elif temp >= 90:
    print("주의")  # print("위험")
else:
    print("정상")

# ? 7. 설비 로그 한 줄 분류하기
print("==========7번==========")
입력 = input("로그 한 줄을 입력하세요 :")
로그 = 입력.strip().upper()
if not 로그.startswith("ST="):
    print("형식 오류")
elif 로그.startswith("ST="):
    상태명 = 로그[3:].strip()
    if 상태명 == "NORMAL":
        print("정상")
    elif 상태명 == "WARN" or 상태명 == "WARNING":
        print("주의, 빈 값")
    else:
        print("미등록")

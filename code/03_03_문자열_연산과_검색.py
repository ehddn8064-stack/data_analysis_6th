#  문자열 연산
# * +는 문자열 이어붙이기
# * *는 문자열 반복
print("안녕" + "하세요")  # 안녕하세요
print("안녕" * 5)  # 안녕안녕안녕안녕안녕
print("hello" == "HELLO")  # False
print("hello" != "HELLO")  # True


# len() 함수
greeting = "안녕하세요! 반갑습니다."
print(len(greeting))  # 13
print(len(""))  # 0
print(len(" "))  # 1

# in / not in 연산자
Warning = "WARNING!!!!"
print("WARNING!!!!" in Warning)  # Treu
print("경고" in Warning)  # False

Warning = "WARNING!!!!"
print("WARNING!!!!" not in Warning)  # False
print("경고" not in Warning)  # Treu

# count() 매서드
banana = "banana"
print(banana.count("a"))  # 3
print(banana.count("z"))  # 0

# find(), index() 매서드
email = "hong@company.com"
print(email.find("@"))  # 4
print(email.find("c"))  # 5
print(email.find("!"))  # find는 찾지 못하면 -1

print(email.index("@"))  # 4
print(email.index("c"))  # 5
# print(email.index("!"))  #! index는 찾지 못하면 에러

# starswith(), endswith() 매서드
eq_code = "EQP-001"
print(eq_code.startswith("EQP"))  # True
print(eq_code.startswith("EQP-0"))  # True
print(eq_code.startswith("QQQ"))  # False

print(eq_code.endswith("001"))  # True
print(eq_code.endswith("010"))  # False

# ? 1. 길이 재기
print("==========1번==========")
전화번호 = "01012345678"
print(len(전화번호))

# ? 2. 포함 확인하기
print("==========2번==========")
메세지 = "설비 고장 발생"
print("고장" in 메세지, "/", "정상" in 메세지)  # True / False

# ? 3. 개수 세기
print("==========3번==========")
저장 = "sensor-01-temp"
print(저장.count("-"))  # 2

# ? 4. 위치 찾기
print("==========4번==========")
저장 = "temp_2024"
print(저장.find("_"), "/", 저장.find("!"))  # 4 / -1

# ? 5.시작과 끝 확인하기
print("==========5번==========")
저장 = "sensor_log.csv"
print(저장.startswith("sensor"), "/", 저장.endswith(".csv"))  # True / True

# ? 6. 대소문자 구분 비교하기
print("==========6번==========")
상태_라벨 = "WARNING"
print(상태_라벨 == "WARNING", "/", 상태_라벨 == "warning")  # True / False

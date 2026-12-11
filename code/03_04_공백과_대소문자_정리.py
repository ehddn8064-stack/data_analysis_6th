# 대소문자 조작
status = "NORMAL"
uppered_status = status.upper()  # NORMAL
print("원본 :", status)
print("upper :", uppered_status, uppered_status.isupper())
lowered_status = status.lower()  # normal
print("lower :", lowered_status, lowered_status.islower())

sentence = "this Apple is delicious"
capitalized_sentence = sentence.capitalize()  # "This apple is delicious"
print("capitalize :", capitalized_sentence)
titled_sentence = sentence.title()  # "This Apple Is Delicious"
print("title :", titled_sentence)

# 문자열 공백 정리
status = "     정  상      "
print("원본 :", status)
print("strip :", status.strip())  # 정  상
print("lstrip :", status.lstrip())  # 정  상 -공백-
print("rstrip :", status.rstrip())  # -공백- 정  상

status_2 = "====정=상===="
print("원본 :", status_2)
print("strip :", status_2.strip("="))  # 정=상
print("lstrip :", status_2.lstrip("="))  # 정=상====
print("rstrip :", status_2.rstrip("="))  # ====정=상

# 매서드 체이닝
status = "    NorMal    "
stripped_status = status.strip()
lowered_status = stripped_status.lower()
print(lowered_status)
print("체이닝 미적용 :", lowered_status)

trimmed_status = status.strip().lower()
print("체이닝 적용 :", trimmed_status)

# ? 1. 대문자로 바꾸기
print("==========1번==========")
저장 = "ready"
print(저장.upper())

# ? 2. 소문자로 바꾸기
print("==========2번==========")
저장 = "WARNING"
print(저장.lower())

# ? 3. 단어 첫 글자 대문자로 만들기
print("==========3번==========")
저장 = "kim chul soo"
print(저장.title())

# ? 4. 대소문자 무시하고 비교하기
print("==========4번==========")
저장 = "Fault"
저장_2 = "FAULT"
print(저장 == 저장_2, "->", 저장.lower() == 저장_2.lower())

# ? 5. 대문자인지 소문자인지 검사하기
print("==========5번==========")
저장 = "ABC"
저장_2 = "abc"
저장_3 = "Abc"
print(저장.isupper(), "/", 저장_2.islower(), "/", 저장_3.isupper())

# ? 6.파일명 규칙 한 번에 점검하기
print("==========6번==========")
저장 = "Sensor_LOG.CSV"
소문자 = 저장.lower()
print(
    소문자.startswith("sensor"),
    "/",
    소문자.endswith(".csv"),
    "(통일 전에는",
    저장.islower(),
    ")",
)
# ? 7. 앞뒤 공백 제거하기
print("==========7번==========")
저장 = " 가동중 "
print("[" + 저장.strip() + "]", "(앞뒤 공백 사라짐)")

# ? 8. 한쪽 공백만 제거하기
print("==========8번==========")
저장 = " 대기 "
print("[" + 저장.lstrip() + "]", "/", "[" + 저장.rstrip() + "]")

# ? 9. 특정 문자 제거하기
print("==========9번==========")
저장 = "***경고***"
print(저장.strip("*"))

# ? 10.매서드 이어 붙이기
print("==========10번==========")
저장 = " WARNING "
print(저장.strip().lower())

# ? 11. 결과를 변수에 다시 저장하기
print("==========11번==========")
저장 = " 경보 "
반영 = 저장.strip()
print("[" + 저장 + "]", "->", "[" + 반영 + "]")

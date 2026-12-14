# f-string 기본 사용법
name = "홍길동"
current_year = 2026
birth_yaer = 2000
old_message = name + "님은 " + str(current_year - birth_yaer) + "살입니다."
message = f"{name}님은 {current_year - birth_yaer}살입니다."
print(old_message)
print(message)

print(f"{1/3}")
print(f"{1/3:.2f}")

# ? 1. f-string으로 변수 끼워 출력하기
print("==========1번==========")
설비명 = "PUMP_A"
온도 = 87
결과 = f"설비 {설비명}, 온도 {온도}도"
print(결과)

# ? 2. f-string 안에서 계산하기
print("==========2번==========")
점수_1 = 86
점수_2 = 87
점수_3 = 88
결과 = f"평균 {(점수_1 + 점수_2 + 점수_3) / 3}"
print(결과)

# ? 3. 소수점 자릿수 지정하기
print("==========3번==========")
측정값 = 87.456
결과 = f"{측정값:.1f} / {측정값:.2f}"
print(결과)

# ? 4. 센서 로그 한 줄 정리 리포트 만들기
print("==========4번==========")
문자열 = "5,sensor_2,WARNING,0.78912"
정리 = 문자열.split(",")
결과 = f"[센서 {정리[1]}] 상태{정리[2].lower()}, 측정값 {float((정리[3])):.2f}"
print(결과)

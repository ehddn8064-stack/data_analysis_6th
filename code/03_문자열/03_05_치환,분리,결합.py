# relpace() 매서드
# * relpace("A", "B") 문자열의 모든 A르 B로 교체
raw_status = " 정 상      가   동  "
print(raw_status.replace(" ", ""))

phone_number = "010-1234-5678"
print(phone_number.replace("-", ""))

fruit_basket = "사과, 배, 복숭아, 포도"
print(fruit_basket.replace(",", " /"))

text = " # 정 상#가 동 "
trimmed_text = text.replace(" ", "").replace("#", "")
#       " # 정 상#가 동 " -> "정상#가동" -> "정상가동"
print(trimmed_text)

# split() 매서드
# * split("/") /를 구분자로 사용하여 문자열을 나누고 리스트에 저장한다.
# * 인자로 구분자를 주지 않으면 공백으로 나눈다.
fruit_basket = "사과, 배, 복숭아, 포도"
print(fruit_basket.split(","))
print(fruit_basket.split(", "))

cafe_menu = "에스프레소 아메리카노 카페라떼"
print(cafe_menu.split())

# jpom() 매서드
split_basket = fruit_basket.split(",")
joined_basket = ",".join(split_basket)
print("쪼개짐 :", split_basket)
print("다시 붙임 :", joined_basket)
joined_basket_2 = "".join(split_basket)
print("빈 값으로 붙임 :", joined_basket_2)
joined_basket_3 = "/".join(split_basket)
print("/으로 붙임 :", joined_basket_3)

# split()과 join()을 함께 사용, replace()와 비교
fruit = "사과,배,감"
split = fruit.split(",")  # ["사과" ,"배", "감"]
joined = "/".join(split)  # "사과/배/감"
print("split-join 사용 :", joined)
# * "사과,배,감" => "사과/배/감" => 결과는 replace(",", "/")와 동일
print("replace 사용 :", fruit.replace(",", "/"))

# ? 1. 단어 바꾸기
print("==========1번==========")
저장 = "설비 정상 가동"
print(저장.replace("정상", "점검"))

# ? 2. 공백 기준으로 나누기
print("==========2번==========")
저장 = "PUMP A 03"
print(저장.split())

# ? 3. 쉼표 기준으로 나누기
print("==========3번==========")
저장 = "a,b,c,d"
print(저장.split(","))

# ? 4. 나누는 횟수 제한하기
print("==========4번==========")
저장 = "a,b,c,d"
print(저장.split(",", 1))

# ? 5. 리스트 합치기
print("==========5번==========")
준비 = ["2025", "01", "15"]
결과 = "-".join(준비)
print(결과)

# ? 6. sep으로 이어 출력하기
print("==========6번==========")
print("2025", "01", "15", sep="-")
print("2025", "01", "15", sep=",")

# ? 7. 구분자 통째로 바꾸기
print("==========7번==========")
저장 = "2025/01/15"
split = 저장.split("/")
joined = "-".join(split)
print(joined)

# ? 8. CSV 한 줄에서 값 꺼내 정리하기
print("==========8번==========")
저장 = "1,NORMAL,25.3"
split = 저장.split(",")
joined = "".join(split)
결과 = joined.lower().replace("1", "").replace("25.3", "")

print(결과)

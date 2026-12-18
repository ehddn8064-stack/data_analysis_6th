# 간단한 변수
def greet():
    print("점검을 시작합니다")
    print("장비를 착용하세요")


greet()


def d():
    print(1)


# ? 1. 첫 함수 만들고 호출하기
print("==============1번==============")


def greet():
    print("점검을 시작합니다")


greet()

# ? 2. 반복 코드를 함수로 정리하기
print("==============2번==============")


def call():
    print("결과를 기록합니다")


print("압축기A 온도 확인 중")
call()
print("펌프1 온도 확인 중")
call()

# ? 3. 함수 실행 흐름 추적하기
print("==============3번==============")


def hello():
    print("안녕하세요")


hello()
hello()
# 안녕하세요
# 안녕하세요
# ? 4. 함수로 설비 점검 자동화하기
print("==============4번==============")


def contour():
    print("-------------------")


def inspection_guide():
    print("점검 중입니다.")


contour()
print("설비 A 점검 실행")
inspection_guide()
contour()
print("설비 B 점검 실행")
inspection_guide()
contour()
print("설비 C 점검 실행")
inspection_guide()
contour()
print("설비 D 점검 실행")
inspection_guide()

# 리스트 생성
temps = [25, 26, 24, 28, 27]

# 리스트에는 다양한 객체들을 넣을 수 있다.
exmples = [25, "펌프", [26, 28], {"상태": "정상"}, print]
print(exmples)

# 리스트의 길이
empty = []
print(len(temps), len(exmples), len(empty))

# 인덱싱과 슬라이싱
print(temps[0])  # 25
print(temps[2])  # 24
print(temps[-2])  # 28
# print(temps[5]) #! 범위를 벗어난 인덱스는 에러

# [25, 26, 24, 28, 27]
print(temps[1:4])  # [26, 24, 28]
print(temps[:3])  # [25, 26, 24]
print(temps[2:])  # [24, 28, 27]
print(temps[:])  # [25, 26, 24, 28, 27]
print(temps[1:-1])  # [26, 24, 28]
print(temps[1:4:2])  # [ 26, 28]

# 리스트 값 바꾸기
temps[2] = 99
print(temps)

# in ()
print(99 in temps)
print(99 not in temps)

# append()
temps = [25, 26, 24]
temps.append(28)
temps.append(27)
print(temps)

# insert() 원하는 위치에 삽입
temps.insert(3, 99)
print(temps)  # [25, 26, 24, 99]

# extend() 리스트 이어붙이기
temps_2 = [34, 12, 56, 48]
temps.extend(temps_2)
print(temps)

# append()와 exten()의 차이
list_1 = [4, 3, 5, 4]
list_2 = [5, 8]
list_1.append(list_2)  # [4, 3, 5, 4, [5, 8]]
print("append", list_1)
list_1 = [4, 3, 5, 4]
list_1.extend(list_2)  # [4, 3, 5, 4, 5, 8]
print("extend", list_1)

# ? 1. 나만의 데이터 리스트 만들기
print("==========1번==========")
temps = [25, 26, 24, 27, 26]
print(temps)
print(len(temps))
empty = []
print(len(empty))

# ? 2. 인덱스로 값 꺼내기
print("==========2번==========")
temps = [22, 24, 27, 29, 26, 23]
print(temps[0])
print(temps[2])
print(temps[-1])

# ? 3. 인덱스로 꺼낸 값 계산하기
print("==========3번==========")
output = [120, 95, 130, 110, 88, 102]
first = output[0]
last = output[-1]
print(first + last)
print((first + last) / 2)

# ? 4. 슬라이싱으로 구간 자르기
print("==========4번==========")
temps = [22, 24, 27, 29, 26, 23, 25, 28, 30, 21]
print(temps[:3])
print(temps[-3:])
print(len(temps[:3]))
print(len(temps[-3:]))

# ? 5. 데이터를 두 구간으로 나누기
print("==========5번==========")
hours = [3, 4, 5, 6, 5, 4, 6, 7, 8, 7, 5, 3]
first = hours[:6]
second = hours[-6:]
print(len(first), len(second))

# ? 6. 값 찾아 바꾸기
print("==========6번==========")
temps = [25, 26, 240, 28, 27]
print(240 in temps)
위치 = temps.index(240)
print(위치)
제거 = temps.remove(240)
수정 = temps.insert(2, 24)
print(temps)
print(240 in temps)

# ? 7. 측정값 추가하기
print("==========7번==========")
temps = []
추가 = temps.append(30)
추가_2 = temps.insert(0, 28)
추가_3 = temps.extend([31, 32])
print(temps)

# ? 8. 잘못된 값 제거하기
print("==========8번==========")
temps = [25, 26, 999, 24, 28, 26]
제거 = temps.remove(999)
print(temps)
저장 = temps.pop(1)
print(저장)
del temps[0]
print(temps)

# ? 9. 정렬하고 탐색하기
print("==========9번==========")
temps = [27, 24, 30, 22, 26, 24, 28]
오름차순_정렬 = temps.sort()
print(temps)
내림차순_정렬 = temps.reverse()
print(temps)
개수 = temps.count(24)
위치 = temps.index(24)
print(개수, 위치)

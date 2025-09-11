# 파이썬의 함수
# 모듈을 불러와서 사용해야 하는 것 : math, floor 등 =>모듈 = import, from등
# 모듈을 불러오지 않고 바로 사용 가능한 것 : print등 => 내장함수

# len() : 자료구조의 길이를 구하는 함수
print(len('python'))         #6
print(len([1,2,3]))            #3
print(len((1,'a')))             #2

# max : 제일 큰 값 구하기
print(max([1,2,3,4,5]))     #5

# min : 제일 작은 값 구하기
print(min([1,2,3,5,4]))     #1

# round : 반올림 0.5이상이면 ->1
print(round(4.6))          #5
print(round(4.2))          #4
print(round(5.578,2))   #5.58

# sort : 리스트를 순차적을 정렬
print(sorted([3,1,2]))             #[1, 2, 3]
print(sorted(['a', 'c', 'b']))      #['a', 'b', 'c']

# reversed : 역순으로 정렬
print(list(reversed([3,1,2])))        #object 출력 -> list로 변환

# sum : 합계
print(sum([1,2,3]))

# type : 자료형 확인
print(type(123))
print(type('abc'))
print(type([1,2,3]))

# abs : 절대값 구하기
print(abs(-3))
print(abs(-1.2))

# enumerate : 리스트에 인덱스 붙이기
for i, value in enumerate(['a','b','c']):
    print(i, value)

# zip : 튜플 묶기, 위치를 기반으로 조합
t1 = ('a','b','c')
t2 = ('c','d','e')
print(list(zip(t1,t2)))       #zip=<zip object at 0x00000294149BF6C0>=>list=[('a', 'c'), ('b', 'd'), ('c', 'e')]


# 날짜와 시간
# 모듈 불러오기
from datetime import datetime, date, time

# 시간 생성하기
# 연도, 월, 일 , 시, 분 , 초
dt = datetime(2025,9,11,12,38,00)

# 날짜와 시간 꺼내기
print(dt.day)         # 11일
print(dt.minute)    # 38분

# 언제 활용할까?
# 상품의 주문시간을 저장
# 사용자가 업로드한 파일을 날짜별로 저장

# 날짜와 시간으로 분리
print(dt.date())        #2025-09-11
print(dt.time())        #12:38:00

# 문자열 -> 시간 객체로 변환
date_str = '20250911'
# 문자열 , 포맷
# 포맷이 필요한 이유 : 
# 날짜 - 연도, 월, 일 , 시, 분 , 초
print(datetime.strptime(date_str, '%Y%m%d '))
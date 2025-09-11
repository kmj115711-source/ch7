# math 모듈 가져오기
# mate란?
# => 파이썬에서 제공하는 기능 중 하나로 수학 함수를 가지고 있음(abs, sum등)

# import math

# # math 모듈의 ceil과 floor함수 사용하기
# # ceil : 올림
# # floor : 내림

# print(math.ceil(3.14))       #4
# print(math.floor(3.14))     #3


# 모듈에서 함수만 가져오기
# from math import ceil, floor   #(or)*

# # 함수 이름 그대로 사용가능
# ceil(3.14)
# floor(3.14)


# random 모듈을 가져와서 
# randint(시작, 끝) 함수로
# 1~6 사이의 랜덤 숫자 6개를 뽑아보세요

from random import randint

for n in range(6):
    print(randint(1,6))


# time 모듈을 가져와서 
# sleep(초) 함수로
# 2초 동안 기다린 뒤 "끝!"을 출력하세요

import time

time.sleep(2)
print('끝!')


# os 모듈을 가져와서 
# getcwd() 함수로
# 현재 작업 경로를 출력하세요

import os

print(os.getcwd())



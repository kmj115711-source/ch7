# bus 클래스를 만들어주세요
# 속성 : 노선번호, 누적 승객수
# 같은 버스에 승객을 여러번 태우면 누적 인원수가 계산됩니다

# 실행결과 ) 
# 9번 버스에 승객 10명이 탑승했습니다 ( 총10명 )
# # 9번 버스에 승객 5명이 탑승했습니다 ( 총15명 )
# 111번 버스에 승객 3명이 탑승했습니다 ( 총3명 )
# 111번 버스에 승객 6명이 탑승했습니다 ( 총9명 )

class Bus :
    def __init__(self,busnum):
        self.bus_num = busnum
        self.cnt =0

    def number(self,num):
        self.cnt = self.cnt +num
        print(f'{self.bus_num}번 버스에 승객 {num}명이 탑승했습니다')
        print(f'총 {self.cnt} 명')
        
        
b1 = Bus(9)
b2 = Bus(111)

b1.number(10)
b1.number(5)

b2.number(3)
b2.number(6)



# Subway 클래스를 만들어주세요
# 속성 : 노선번호 , 누적 승객 수 , 누적 요금
# 1인당 요금 : 1500원

# 실행 결과 ) 
# 2호선에 승객 5명이 탑승했습니다. (총 5명, 요금 7500원)
# 2호선에 승객 3명이 탑승했습니다. (총 8명, 요금 12000원)
# 9호선에 승객 10명이 탑승했습니다. (총 10명, 요금 15000원)
# 9호선에 승객 4명이 탑승했습니다. (총 14명, 요금 21000원)

class Subway:
    
    def __init__(self, line, price =1500):
        self.sub_line = line
        self.sub_price = price
        self.cnt = 0
        self.sum_price =0

    def take(self, num):
        self.cnt += num
        self.sum_price += num * self.sub_price
        print(f"{ self.sub_line} 에 승객 {num} 명이 탑승했습니다 (총 {self.cnt}명 , 요금 {self.sum_price} 원)")
       


s2 = Subway('2호선')
s9 = Subway('9호선')

s2.take(5)
s2.take(3)
s9.take(10)
s9.take(4)



# Account (예금) 클래스를 만들어 주세요
# 속성 : 잔액
# 기능 : 입금하기 / 출금하기
# 단, 출금시 예금이 부족하면 "잔액이 부족합니다"를 출력하세요
# 실행 결과)
# 10000원 입금 완료. 현재 잔액: 10000원
# 3000원 출금 완료. 현재 잔액: 7000원
# 잔액이 부족합니다.

class Account:
    balance = 0  # 초기 잔액 0

    def deposit(self, amount):
        self.balance += self.balance + amount
        print(f"{amount}원 입금 완료. 현재 잔액: {self.balance}원")

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance = self.balance - amount
            print(f"{amount}원 출금 완료. 현재 잔액: {self.balance}원")
        else:
            print("잔액이 부족합니다.")

a = Account()
a.deposit(10000)
a.withdraw(3000)
a.withdraw(8000)
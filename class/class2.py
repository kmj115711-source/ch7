# 카페에서 커피를 주문하는 프로그램 작성하기

# 커피 클래스 만들기
# 커피를 주문하면 주문 건수가 올라감
# 속성 : 커피명 (예 : 아메리카노, 라떼), 누적 주문건수

class Coffee:
    def __init__(self, name):
        self.coffee_name = name
        self.cnt = 0

    #커피를 주문하는 함수
    # 매개변수 : 주문수량
    def order(self,num):
        # 누적건수 계산하기
        self.cnt = self.cnt + num
        print(f'{self.coffee_name}를 {num}잔 추가 주문했습니다')
        print(f'총 {self.cnt}잔 ')
c1 =Coffee('아메리카노')
c2 =Coffee('라떼')

# 커피 주문하기
# 아메리카노 주문 = c1
c1.order(2)             #아메리카노를 2잔 추가 주문했습니다 -> 총 2잔
c1.order(3)             #아메리카노를 3잔 추가 주문했습니다 -> 총 5잔

c2.order(1)             #라떼를 1잔 추가 주문했습니다 -> 총 1잔
c2.order(2)             #라떼를 2잔 추가 주문했습니다 -> 총 3잔
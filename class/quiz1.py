# 도서 정보를 저장하기 위한 클래스 만들기
# 속성 : 제목, 저자, 가격
# 기능 : x

class Book : 
    # 클래스에 속성을 넣는 방법 => setdata or 생성자
    def __init__(self, title, author, price):                     #__init__(특별함수)생성자란 = 객체에 필요한 값을 초기화 + 객체 생성
        #외부에서 전달받은 값을 멤버 변수에 저장
        self.book_title = title
        self.book_author = author
        self.book_price = price

# 책의 정보를 보여주는 함수
    def info(self) :
        #책의 멤버변수를 사용해 정보를 출력
        print(f'제목:{self.book_title} 가격:{self.book_author} 저자:{self.book_price}')


# book 클래스로 책 3권 만들기
book1 = Book('파이썬 기초', '홍길동', 10000)
book1.info()

book2 = Book('자료구조', '김철수', 18000)
book2.info()

book3 = Book('알고리즘', '이영희', 20000)
book3.info()

# 같은 클래스로 만든 객체는
# 같은 구조로 만들어졌지만, 각자 다른 데이터를 가지고 있다

# 클래스는 구조는 같지만, 각자 고유한 데이터를 가지고 있는 객체를 표현할 때 사용한다


# 자동차 클래스를 만들어주세요
# 속성 : 모델명, 색상

# 자동차 객체를 2대 만들고 정보를 출력하세요
# 실행 결과 ) 소나타 흰색, 아반떼 검정

class Car :
    def __init__(self, type, color):
        self.type = type                                    #멤버변수 = 매개변수 의 이름이 같아도 인식가능
        self.car_color = color

    def info(self):
        print(f'{ self.type} {self.car_color}')        #소나타 흰색 아반떼 검정

car1 =Car('소나타','흰색')
car1.info()
car2 = Car('아반떼', '검정')
car2.info()                                                     


# order 클래스를 만들어 주세요
# 속성 : 주문 번호, 상품명, 수량
# 기능 : 주문 번호와 상품명 출력
# order 클래스로 객체를 2개 만들고 출력하세요
# 실행 결과)
# 101 노트북3
# 102 마우스5

class Order:
    def __init__(self, id, product, quantity ):
        self.order_id = id
        self.product = product
        self.quantity = quantity

ord1 = Order(101, '노트북', 3)
ord2 = Order(102, '마우스', 5)

print(ord1.order_id ,ord1.product, ord1. quantity )
print(ord2.order_id, ord2.product, ord2. quantity )
# 계산기 클래스 만들기
# 계산기 클래스의 속성 : color(색)

# 클래스가 가질 수 있는 변수의 종류
# 클래스 변수와 인스턴스 변수(멤버변수, 객체 다 같은 말)
# 클래스 변수 : 모든 객체의 공통데이터( 바깥쪽에 따로 나와있음 )
# 인스턴스 변수 : 객체마다 고유한 데이터

class Calc :
    #클래스 변수
    type = '기본 계산기'
    def __init__(self, color):
        #인스턴스 변수(멤버변수)
        self.calc_color = color
        #self 매개변수는 기본으로 작성할 것    
    def add(self, a, b):
        print('결과:' , a+b)
    def sub(self,a, b):
        print('결과:' , a-b)


# 계산기 클래스로 객체 생성
# 첫번째 계산기
calc1 = Calc('white')
# 객체가 가지고 있는 함수 사용하기
# 객체변수 .함수
print(calc1.calc_color)           #white            *함수의 사용법이 기억 안남 => 마우스를 함수 위에 올리면 됨*
print(calc1.type)                   #기본 계산기

# 두번째 계산기
calc2 = Calc('red')
print(calc2.calc_color)          #red
print(calc2.type)                   #기본 계산기



# 새로운 계산기 만들기
# 이전 계산기 상속받기
class NewCalc (Calc):
    # 계산기 종류(클래스 변수)
    calc_type = '공업용 계산기'
    #곱하기 함수 
    def mul(self, a, b):
        print('계산:', a*b)
        # 부모가 물려준 함수 업그레이드 하기
        # 부모가 물려준 함수가 자식과 맞지 않을때는 
        # =>자식에 맞게 재정의 가능 => 메소드 오버라이드
    def add(self, a, b):
        print('덧셈결과:' , a+b)

# 새로운 계산기로 객체 생성하기
# new = NewCalc( 'red' )
# 계산기가 가지고 있는 기능 확인
# new.add(10, 5)                          #덧셈 결과 : 15
# new.sub(10, 5)
# new.mul(10, 5)

new1 = NewCalc('red')
print(new1.calc_color)                      #red
print(new1.calc_type)                       #공학용 계산기

new2 = NewCalc('black')
print(new2.calc_color)
print(new2.calc_type)


# 클래스 변수 사용하기
# 클래스 이름.클래스변수
print(NewCalc.calc_type)                #공학용 계산기
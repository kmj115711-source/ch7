# 동물 클래스 만들기

class Animal:
    def bark(self):
        print('동물이 소리를 낸다')

# 부모에게 물려받은 함수를 자식 클래스에 맞게 고치기
# => 부모에게 물려받음 함수가 자식의 비즈니스와 맞지 않으면 함수를 재정의 할 수 있다
# => 메소드 오버라이드
class Dog(Animal):
     def bark(self):
        print('멍멍!')

# 객체생성
dog = Dog()    #강아지는 강아지 소리를 내고 
dog.bark()      #동물이 소리를 낸다  = > 멍멍!

# 고양이 클래스 만들기
class Cat(Animal):
     def bark(self):
        print('먀옭')

cat = Cat()     #고양이는 고양이 소리를 내기 
cat.bark()        #동물이 소리를 낸다 => 먀옭

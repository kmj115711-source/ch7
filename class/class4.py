# 사람 클래스 만들기
class Person:
    def eat(self):
        print('밥을 먹는다')
    def sleep(self):
        print('잠을 잔다')

# 학생 클래스 만들기
# 학생 클래스에도 eat, sleep이라는 함수 추가하기
class Student(Person):          #Student 클래스는 Person클래스를 상속받아
           pass                           # =>eat 과 sleep을 물려 받았음



# 학생 클래스에 함수가 추가 됐는지 확인
stu = Student()
stu.eat()
stu.sleep()

# 또 다른 자식 클래스 만들기
# =>[ class '클래스이름'(상속받고자 하는 클래스 이름명) : ]
class Teacher(Person) :
    pass

# 객체 생성 
t = Teacher()
t. eat()
t.sleep()


# 자식 클래스 확장하기
class Student(Person):          
        def study():
             print('학생을 공부를 한다')  

class Teacher(Person) :
    def teach():
      print('학생들을 가르친다')             

stu = Student()
stu.eat()           #부모가 물려준 기능
stu.sleep()        #부모가 물려준 기능
stu.study()        #자식에서 확장한 기능

# 교수 객체 생성 
t = Teacher()
t. eat()                 #부모가 물려준 기능
t.sleep()              #부모가 물려준 기능
t.teach()              #자식에서 확장한 기능
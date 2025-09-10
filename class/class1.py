# 학생 클래스 만들기
class Student :
    # 생성자
    def __init__(self, id, name, grade):
        # 학생의 정보를 저장 , 멤버변수 = 새로운 값
            self.stu_id = id
            self.stu_name = name
            self.stu_grade = grade

    def info(self):
        print(f'학번: {self.stu_id} 이름: {self.stu_name}')

# 클래스로 객체 생성 (학생의 정보x-> 생성x)
# 객체를 생성할때 생성자(__init__)가 호출됨
# => 학생 데이터를 강제로 입력 시킬때 생성자를 사용한다
stu1 = Student(101,'둘리', 2)
stu1.info()                                 #학번: 101 이름: 둘리

# 두번째 학생 만들기 => 객체 생성시 무조건 학생 정보 입력
# 생성자의 매개변수에 맞게 값을 입력
stu2 = Student(102,'도우너', 2)

# 학생의 정보를 하나씩 출력
# 객체 . 멤버변수
print(stu2.stu_id)
print(stu2.stu_name)
print(stu2.stu_grade)
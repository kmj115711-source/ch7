# Animal(동물) 클래스를 만들어주세요
# 기능 : eat()

# dog 클래스를 만들고 animal 클래스를 상속 받으세요
# 기능 : bark()

# 마지막으로 dog 객체를 만들고, 모든 기능을 실행하세요
# 실행결과 )
# 동물이 먹습니다.
# 강아지가 짖습니다.

class Animal :
    def eat(self):
        print('동물이 먹습니다')

class Dog(Animal):
    def bark(self):
        print('강아지가 짖습니다')

a = Animal()
a.eat()

d = Dog()
d.eat()
d.bark()

# book 클래스를 만들어 주세요 - 기능 : read()
# Ebook 클래스를 만들어 주세요 - 기능 :download()
# Ebook 클래스에서book을 상속받고
# # Ebook이 가지고 있는 모든 기능을 실행하세요
# 실행 예시)
# 책을 읽습니다.
# 전자책을 다운로드 합니다.

class Book :
    def read(self):
        print('책을 읽습니다')


class EBook(Book):
    def download(self):
        print('전자책을 다운로드 합니다')

b1 =Book
b1.read()

eb = EBook
eb.read()
eb.download()



# Monster 클래스를 만들어 주세요 - 기능 : attack()
# Slime 클래스를 만들어 주세요 - 기능 : jump_attack()
# Slime 클래스에서 monster를 상속받고
# Slime이 가지고 있는 모든 기능을 실행하세요
# 실행 예시 )
# 몬스터가 기본 공격을 합니다!
# 슬라임이 점프해서 몸통 박치기를 합니다!


class Monster:
    def attack(self):
        print('몬스터가 기본 공격을 합니다!')

class Slime(Monster):
    def jump_attack(self):
        print('슬라임이 점프해서 몸통 박치기를 합니다!')

m = Monster
m.attack

s = Slime
s.attack()
s.jump_attack()
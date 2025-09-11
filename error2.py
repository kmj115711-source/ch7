# 오류 여러개 처리하기
# 발생하는 오류에 따라 except 블록을 찾아간다
# try :
#     # lis = [1,2,3]
#     # lis[3]
#     4/0
# except  IndexError as e :
#     print('인덱스 에러 발생')
    
# except  ZeroDivisionError as e : 
#     print('나누기 에러 발생')

# lis = [1,2,3]
# lis[3]  #IndexError

# 4/0     #ZeroDivisionError

# except 블록 하나로 에러 여러개 처리하기
# try :
#     lis = [1,2,3]
#     lis[3]
#     #4/0
# except ( IndexError, ZeroDivisionError)  as e :
#   print(e)
    
# try - except - else구조
# else : 오류가 발생하지 않으면 실행되는 블록

# 술집에 온 사람의 나이를 확인하고 입장 여부를 판단하는 코드
try :
    # 사람의 나이 입력받기 = str -> int
    age = int(input())       
except ValueError as e:
   print('사람의 나이가 정확하지 않습니다')
else:
    # 에러가 발생되지 않았으면
    # 프로그램을 이어서 작성
    # 사람의 나이가 18살 이하면 입장불가
    if age <= 18 :
        print('입장 불가!')
    else :
        print('입장 가능~')
   

# try - except - finally 구조
# finally는 오류와 상관없이 항상 실행됨
# f를 try와 finally 모두 사용하기 위해서 
# f를 전역 변수로 선언
# 전역변수란 = 제일 밖에서 선언되어 모든 곳에서 사용할 수 있다
f = None #빈값
f = open('test.txt', 'w')
try : 
      #f가 선언된곳
      #f는 try안에서만 사용 가능한 지역 변수
      f = open('test.txt', 'r')
except FileNotFoundError as e :
      print(e)
finally:
      #에러 발생 여부와 상관없이 항상 실행되야 하는 코드
      # f는 try를 벗어나면 사용할 수 없다
      if f == None:
           print('파일이 없습니다')
      else:
           print('파일을 닫았습니다')
      f.close()
      
# def painter():
#     print("Painting")

# painter()

#___________________________________________________________________________________

# def painter(mobile):
#     print("Message:",mobile)

# painter("Paint My House")        # Message: Paint My House

#___________________________________________________________________________________

#1. CREATE A FUNCTION CALLED add(), sub(), mul(), div()
# AND GET THE INPUT FOR A AND B INSIDE EVERY FUNCTION THEN PRINT THE RESULT 


# def add():
#     a = int(input("Enter No :"))
#     b = int(input("Enter No :"))
#     print(a+b)

# print("WELCOME TO PYTHON")                          # PRINT FUNCTION ONLY RUN OUTPUT IS "WELCOME TO PYHTON"


# def add():
#     print("ADDICTION")
#     a = int(input("Enter No :"))        #10
#     b = int(input("Enter No :"))        #30
#     print(a+b)

# add()                                   # output is 40

# def sub():
#      print("SUBRACTION")
#      a = int(input("Enter No :"))       #20
#      b = int(input("Enter No :"))       #10
#      print(a-b)

# sub()                                   # output is 10

# def mul():
#      print("MULTIPULICATION")
#      a = int(input("Enter No :"))       #10
#      b = int(input("Enter No :"))       #20
#      print(a*b)

# mul()                                   # output is 200

# def div():
#      print("DIVISION")
#      a = int(input("Enter No :"))        #20
#      b = int(input("Enter No :"))        #2
#      print(a/b)

# div()                                    # output is 10.0

#__________________________________________________________________________________

# def painter():
#     print("Message")

# painter()                        # Message

#_________________________________________________________________________________



#___________________________________________________________________________________


#2. GET A INTEGER NUMBER  FROM USER AND PASS IT TO THE FUNCTION CALLED findevenorodd().
# LET THE FUNCTION PRINT WHETHER THE NUMBER IS EVEN OR ODD.

# def findevenorodd():
#     if(num%2==0):          # num is not define
#         print("Even")
#     else:
#         print("Odd")

# findevenorodd()

#___________________________________________________________________________________

# def findevenorodd(b):
#     print(b)                # B: 10

# findevenorodd(10)         

#____________________________________________________________________________________

# def findevenorodd(b):
#     print(b)                  # B: 20

# a = 20
# findevenorodd(a)

#_____________________________________________________________________________________

# def findevenorodd(b):
#     if(b%2==0):
#         print("Even")           
#     else:
#         print("Odd")             # output is "ODD"
# a = 15
# findevenorodd(a)

#_____________________________________________________________________________________

# def findevenorodd(b):

#     if(b%2==0):
#         print("Even")              # output is "EVEN ""    
#              
#     else:
#         print("Odd")

# a = int(input("Enter No:"))       # USER INPUT : 20
# findevenorodd(a)

#_____________________________________________________________________________________


#3. GET "a" INTEGER NUMBER FROM USER AND PASS IT TO THE FUNCTION CALLED  " findpassorfail() ".
#let the function print whether the number is "EVEN" or "ODD "" 

# def findpassorfail(mark):

#     if(mark%2==0):
#         print("Pass")

#     else:
#         print("Fail")           # 25 % 2 = 1 is odd number ,so output is "fail"

# a = int(input("Number:"))       # user input is 25
# findpassorfail(a)

#____________________________________________________________________________________________

#4. GET INPUT FOR "a" AND "b" AND PASS IT TO THE FUNCTION CALLED  " printrange() "".
#Let the function print number from " a to b "".

# def printrange():
#     for i in range (1,11):
#         print(i)                 #output is 1 2 3 4 5 6 7 8 9 10

# printrange() 

#_______________________________________________________________________________

# def printrange(r1,r2):
#     for i in range (r1,r2):
#         print(i)                   #output is 1 2 3 4 5 6 7 8 9 10

# printrange(1,11)

#_________________________________________________________________________________

#4. GET INPUT FOR "a" AND "b" AND PASS IT TO THE FUNCTION CALLED  " printrange() "".
#Let the function print number from " a to b "".

# def printrange(a,b):                              def printrange(r1,r2):
#     for i in range(a,b):                              for i in range(r1,r2):
#         print(i)                      #OR                  print(i)

# a = int(input("Enter A :"))                       a = int(input("Enter A :")) 
# b = int(input("Enter B :"))                       b = int(input("Enter B :"))
# printrange(a,b)                                   printrange(a,b)
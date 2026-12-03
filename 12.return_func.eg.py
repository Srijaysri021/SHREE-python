# def painter():
#     print("I am a painter")

# painter()

# #________________________________________________

# def painter1():
#     return "i am Sridhar"    # this function is not running because we are not calling it

# painter1()

# #________________________________________________

# def painter2():
#     return "i am Sridhar"

# print(painter2())

# #________________________________________________

# def painter3():
#     return "i am Sridhar"

# msg = painter3()
# print(msg)

# #________________________________________________

# def valueoda():
#     return 10

# a=valueoda()
# print(a)

#________________________________________________

#1. SET s_username = "Sridhar" & s_password = "123". get input fr "uname" and "password".
#create a function called validate().
#if uname and password matches the function should return "true" else "false".

# s_username = "sridhar"
# s_password = "123"

# uname = input("Enter your username: ")
# password = input("Enter your password: ")

# def validate():
#     if(s_username == uname and s_password == password):
#         print("correct")
#     else:
#         print("wrong")

# validate()

#PROGRAM 

# s_username = "sridhar"
# s_password = "123"

# uname = input("Enter your username: ")
# password = input("Enter your password: ")

# def validate():
#     if(s_username == uname and s_password == password):
#         return "true"
#     else:
#         return "false"

# a= validate()
# print(a)

#2. (a+b)*c
#GET INPUT "A" AND "B" AND FUNCTION CALLED "add()" WHICH SHOULD RETURN SUM OF "A" AND "B" .
#AND MULTIPLY THAT SUM WITH "C".


# a = int(input("Enter value of a: "))
# b = int(input("Enter value of b: "))
# c = int(input("Enter value of c: "))

# def add():
#     return a + b

# result = add() * c
# print(result)

#_________________________________________________

# a = int(input("Enter value of a: "))
# b = int(input("Enter value of b: "))
# c = int(input("Enter value of c: "))

# def add(a, b):
#     return a + b

# result = add(a, b) * c
# print(result)   

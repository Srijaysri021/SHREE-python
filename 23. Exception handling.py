# print ("hi")
# print ("bye")
# printt ("Okay")     


# NameError: <Compile Time Error>

#_____________________________________________________

# a = int(input())    # 20
# b = int(input())    # sri
# print(a+b)

# ValueError: <Run Time Error>
#______________________________________________________     

# a = 10
# b = 20

# average = a + b /2     
# print(average)          # 20.0 logical error 

#____________________________________________________

a = 10
b = 20

average = (a + b) /2
print(average)             # 15.0


#____________________________________________________

# try:
#     a =int(input("Enter A No :"))  # 20
#     b =int(input("Enter B No :"))  # 10
#     print(a+b)                     # 30

# except Exception:
#     print("Something")             

#___________________________________________________

# try:
#     a =int(input("Enter A No :"))  # 20
#     b =int(input("Enter B No :"))  # sri
#     print(a+b)

# except Exception as e:
#     print("Something",e)      # Something invalid literal for int() with base 10: 's'

#_____________________________________________________

# try:
#     a =input("Enter A No :")    # Hi
#     b =input("Enter B No :")    # Lavanya
#     print(a+b)                  # Hi Lavanya

# except Exception as e:
#     print("Something",e)      
# 
#________________________________________________________

# try:
#     a =input("Enter A No :")    # Hi
#     b =input("Enter B No :")    # Lavanya
#     print(a/b)

# except Exception as e:
#     print("Something",e)        # Something unsupported operand type(s) for /: 'str' and 'str'

#__________________________________________________________

# a = int(input("Enter NO:")) #    # ValueError: invalid literal for int() with base 10: 'Lavanya'

#___________________________________________________________

# try:
#     a = int(input("Enter No: "))  # lavanya

# except ValueError as e:
#     print("Value Error",e)    # Value Error invalid literal for int() with base 10: 'lavanya'

#___________________________________________________________

# try:
#     a = int(input("Enter No: ")) # 10
#     b = int(input("Enter No: ")) # 20
#     c = input()                  # 30
#     print(c/a)            # TypeError: unsupported operand type(s) for /: 'str' and 'int'

# except ValueError as e:
#     print("Value Error",e)

#______________________________________________________________

# try:
#     a = int(input("Enter No: ")) # 10
#     b = int(input("Enter No: ")) # 20
#     c = input()                  # Lavanya
#     print(c/a)

# except ValueError as e:
#     print("Value Error",e)

# except TypeError as e:
#     print("TypeError",e)   # TypeError unsupported operand type(s) for /: 'str' and 'int'

#_________________________________________________________________

# try:
#     a = int(input("Enter No: ")) # 10
#     b = int(input("Enter No: ")) # 20
#     c = input()                  # Lavanya
#     print(d)                     # NameError: name 'd' is not defined. Did you mean: 'id'?

# except ValueError as e:
#     print("Value Error",e)

# except TypeError as e:
#     print("TypeError",e)

#_____________________________________________________________________

# try:
#     a = int(input("Enter No: ")) # 10
#     b = int(input("Enter No: ")) # 20
#     c = input()                  # Lavanya
#     print(d)                     # NameError: name 'd' is not defined. Did you mean: 'id'?

# except ValueError as e:
#     print("Value Error",e)

# except TypeError as e:
#     print("TypeError",e)

# except Exception:
#     print("Something Wrong")    # Something Wrong

#_______________________________________________________________________

# try:
#     a = int(input("Enter No: "))  # 10
#     b = int(input("Enter No: "))  # 20

# except ValueError as e:
#     print("Value Error",e)

# except Exception:
#     print("Something Wrong")

# finally:
#     print("Completed")              # completed

#_______________________________________________________________

# try:
#     a = int(input("Enter No: "))  # 10
#     b = int(input("Enter No: "))  # Lavanya

# except ValueError as e:
#     print("Value Error",e)        # Value Error invalid literal for int() with base 10: 'lavanya'

# except Exception:
#     print("Something Wrong")

# finally:
#     print("Completed")            # completed

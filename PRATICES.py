# a = [1,2,3]
# b = [1,2,3]

# print (a==b)   #True
# print(a is b)  #False

# c = a
# print(c is a)  #True

# c.append(4)
# print(a)       # [1, 2, 3, 4]

# print(id(a) == id(c))  #True
# # print(id(a) == id(b))  #False


#_______________________________________________________________________________________________

# for row in range(6):

#     for col in range(7):
#         if ((row == 0 and  col % 3 != 0 ) or (row == 1 and col % 3 == 0) or (row - col ==  2) or (row + col == 8)):
#             print("*", end=" ")

#         else:
#             print(" ", end=" ")          # HEART STAR PATTERN
#     print()


#________________________________________________________________________________________________

# x = 50
# y = 60

# if x > 0:
#     if x <= 120:
#         z = x * 4
#         if z < 200:
#             x = x // 10

#         else:
#             z = x * 3
# else:
#     z = -x + y
        

# print(x)     # 50
# print(z)     # 150


#________________________________________________________________________________________________


# nums = [1,2,3]
# print(nums.get[0])     # error


#________________________________________________________________________________________________


# x = [1,2,3]
# x.append(4)
# x.remove(2)
# print(x)

#_______________________________________________________________________________________________

# print("A","B","C", sep="-")

# #________________________________________________________________________________________________

# print("HELLO",end=" ")
# print("WORLD")

#______________________________________________

# name ="sridhar"
# college = "achariya"
# city = "pondicherry"

# # print(f"My name is {name}",f"MY college is {college}",f"My city is {city}")

# s=10
# print(id(s))


# s+=20
# print(id(s))


# x =5 
# y="john"
# a,b,c = 2,5,8
# print(a,b,c,x,y)    #2585 john


# p =q=r=0            #repeated above all the value

# a =[1,2,3]
# b = a 
# b.append(4)
# print(a)            #1234

# a, b =10,20
# a, b =b, a
# print(a,b)           #20 10

# x = 10
# x = "ten"
# print(type(x))       #class str

# x = 5
# del x
# print(x)             #delete x

# a=10             #INT
# b=3.14           #FLOAT
# c=2 + 3j         #COMPLEX
# d= True          #BOOL
# e="Pyhton"       #STRING
# f= None          #NONETYPE









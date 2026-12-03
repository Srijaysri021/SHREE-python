#1. CREATE A "CLASS" CALLED "STUDENT"
#CREATE A VARIABLE = "NAME" AND "REGISTER" NO USING "CONSTRUCTOR"
#CREATE A FUNCTION CALLED DISPLAY WHICH SHOULD DISPLAY THE "NAME" AND "REGISTER NUMBER" OF THE "STUDENT"

# class student:
#     def __init__(self):
#         self.name = "sridhar "
#         self.regno = "1234 "

#     def display(self):
#         print("Name:",self.name)
#         print("Register No :",self.regno)

# s1 = student()
# print(s1.name)
# print(s1.regno)

# s1.display()

#_____________________________________________________________________________

# class student:
#     def __init__(self):
#         self.name = "sridhar "
#         self.regno = "1234 "

#     def display(self):
#         print("Name:",self.name)
#         print("Register No :",self.regno)

# s1 = student()
# s2 = student()

# s1.name = "BALA"
# s1.regno = "5421"

# s2.name = "Kalai"
# s2.regno = "1234"

# s1.display()
# s2.display()

#____________________________________________________________

#2. CREATE A CLASS CALLED FRUIT 
#CREATE A VARIABLE CALLED COLOR USING  __init__METHOD 
#CREATE A OBJECT CALLED APPLE "PASS THE COLOR VARIBALE AS A PARAMETER THROUGH OBJECT".

# class fruit:
#     def __init__(self):
#         self.color = "BLACK "

# apple = fruit()
# print(apple.color)      # BLACK

#_________________________________________________________________

# class fruit:
#     def __init__(self):
#         self.color = "BLACK "

# apple = fruit()

# apple.color = "RED"
# print(apple.color)      # RED

#________________________________________________________________

# class fruit:
#     def __init__(self):
#         self.color = "BLACK "

# apple = fruit("RED")
# print(apple.color)      # ERROR :__INIT__ ()TAKE 1 POSITIONAL ARGUMENT BUT 2 WERE GIVEN

#________________________________________________________________

# class fruit:
#     def __init__(self,col):
#         self.color = col

# apple = fruit("RED")
# print(apple.color)         #RED

#________________________________________________________________

#3. CREATE A "class" CALLED "Partner".
#create a variable = "name" and "Phone number" using constructor
#create a function called "display" which should display the "name" and "phone number" of the "Partner".

# class partner:
#     def __init__(self,name,ph_no):
#         self.name = name
#         self.ph_no = ph_no

#     def display(self):
#         print("Name:",self.name)
#         print("Phone no:",self.ph_no)

# t1 = partner("Lavanya","+91 9884606814")
# t2 = partner("Sridhar","+91 8637623763")

# t1.display()
# t2.display()

#3. CREATE A "class" CALLED "teacher".
#create a variable = "name" and "register number" using constructor
#create a function called "display" which should display the "name" and "register number" of the "teacher".

# class teacher:
#     def __init__(self,name,regno):
#         self.name = name
#         self.regno = regno

#     def display(self):
#         print("Name:",self.name)
#         print("Register no:",self.regno)

# t1 = teacher("Vijay","123")
# t2 = teacher("Trisha","321")

# t1.display()
# t2.display()


#4.CREATE A "class" CALLED "calculator"
#CREATE 2 VARIBALE "a AND b"
#create a function called " add,sub,mul,div " all function should take 2 varibales as parameter.
#pass the "a and b" value through object()

class calculator:
    def __init__(self,a,b):
        self.num1 = a
        self.num2 = b

    def add(self):
        print("add:",self.num1 + self.num2)
        print("sub:",self.num1 - self.num2)
        print("mul:",self.num1 * self.num2)
        print("div:",self.num1 / self.num2)

obj = calculator(10,5)
obj.add()
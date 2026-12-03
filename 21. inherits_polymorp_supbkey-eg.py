# class shape():
#     def area(self):
#         return 0

# s1 = shape()
# s1.area                 # bling

# #______________________________________

# class shape():
#     def area(self):
#         return 0

# s1 = shape()
# print(s1.area())          # 0

#________________________________________


#1, Create base class called shape with a method area() tat return 0 .create a derived class called rectangle 
# that inherits from shape and overides the area() method to calcute and return the area of a rectangle

# class shape():
#     def area(self):
#         return 0

# class rectangle(shape):     # inherits
#     def area(self):
#         l = 10
#         b = 20
#         print(l*b)

# r1 = rectangle()
# r1.area()                  # 200


#2. create a base class called PERSON with a constructor that takes a name as a parameter . 
# create a derived class called STUDENT that inherits from PERSON and has a constructor that takes a parameter called "GRADE".
# write a method in "STUDENT" to display the name and grade of the student . use SUPERKEYWORD to achieve this.

# class Person():
#     def __init__(self,name):
#         self.name = name

# class Student(Person):
#     def __init__(self,grade):
#         self.grade = grade

# s1 = Student()            #TypeError ; student . __init__() missing 1 required positional argument "grade"

#_______________________________________________

class Person():
    def __init__(self,name):
        self.name = name

class Student(Person):
    def __init__(self,grade):
        print(grade)

s1 = Student("A")      # A

#________________________________________________
# class Person():
#     def __init__(self,name):
#         self.name = name

# class Student(Person):
#     def __init__(self,grade):
#         self.grade = grade

#     def display(self):
#         print(self.name, self.grade)

# s1 = Student("Sridhar" "A")
# s1.display()                         # AttributeError: 'Student' object has no attribute 'name"

#_______________________________________________

# class Person():
#     def __init__(self,name):
#         self.name = name

# class Student(Person):
#     def __init__(self,name,grade):
#         super().__init__(name)
#         self.grade = grade

#     def display(self):
#         print(self.name, self.grade)

# s1 = Student("Sridhar","A")
# s1.display()                           # Sridhar A

#_____________________________________________________

# create a base class called VECHILE with a method Start() that print "vechile started" 
# create a derived class called CAR that inherits from VECHILE and OVERRIDES the Start()method to print "car started"

class vechile():
    def start(self):
        print("vechile started")

class car(vechile):
    def start(self):
        print("car started")

c1 = car()
c1.start()


#4. create a base class called Employee with properties name and salary . create a derived class called Manager 
# that inherits from employee and adds a property department . 
# write a method in manager to display the name ,salary and department of the manager

# class employee():
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

# class manager(employee):
#     def __init__(self, department):
#         self.department = department

#     def display(self):
#         print(self.name,self.salary,self.department)


# m1 = manager("GEN AI")
# m1.display()                     #AttributeError: 'manager' object has no attribute 'name'


#_____________________________________________________

# class employee():
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

# class manager(employee):
#     def __init__(self,name,salary,department):
#         super().__init__(name,salary)
#         self.department = department

#     def display(self):
#         print(self.name,self.salary,self.department)


# m1 = manager("Sridhar","35000","Gen Ai")
# m1.display()                                  # Sridhar 35000 Gen Ai
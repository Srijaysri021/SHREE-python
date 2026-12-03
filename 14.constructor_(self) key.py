# class laptop:
#     def display(self):
#         print("This is a laptop")

# hp = laptop()
# hp.display()

#________________________________________________

# class laptop:
#     def __init__(self):        # constructor # ___init___ is a special method in Python that is automatically called when an object of a class is created. It is used to initialize the attributes of the class.
#         print("This is a DEMO laptop")
#     def display(self):
#         print("This is a laptop")

# hp = laptop()

#________________________________________________

# class laptop:
#     def __init__(self):        # constructor # ___init___ is a special method in Python that is automatically called when an object of a class is created. It is used to initialize the attributes of the class.
#         self.price = 0
#         self.ram =" "
#         self.proc = " "

#     def display(self):                 #(self) key refer the object (hp)
#         print("This is a laptop")          

# hp = laptop()
# hp.price = 50000
# hp.ram = "8GB"
# hp.proc = "i7"

# print(hp.price)

#_____________________________________________________


# class laptop:

#     def __init__(self):
#         self.price = 0
#         self.ram = " "
#         self.proc = " "



#     def display(self):
#         print("Price:",self.price)
#         print("Ram:",self.ram)
#         print("Processor:",self.proc)

# hp = laptop()
# hp.price = 50000
# hp.ram = "8GB"
# hp.proc = "i7"

# hp.display()


#____________________________________________________________________________

class laptop:

    def __init__(self):
        self.price = 0
        self.ram = " "
        self.proc = " "



    def display(self):               # self key refer (HP)
        print("Price:",self.price)   # self key refer (DELL)
        print("Ram:",self.ram)
        print("Processor:",self.proc)

hp = laptop()
hp.price = 50000
hp.ram = "8GB"
hp.proc = "i7"

dell = laptop()
dell.price = 60000
dell.ram = "16GB"
dell.proc = "i7"

hp.display()
dell.display()
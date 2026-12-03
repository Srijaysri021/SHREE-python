
# class a():
#     def display(self):
#         print("you are in class A")

# class b():
#     def display(self):
#         print("you are in class B")

#__________________________________________________________

# class a():
#     def __init__(self):
#         print("A")
#     def display(self):
#         print("you are in class A")

# class b():
#     def display(self):



#         print("you are in class B")

# object = a()              # A

#______________________________________________________

# class a():

#     def __init__(self):                   #INIT FUNCTION DIRECT CALL
#         print("A")
#     def display(self):
#         print("you are in class A")

# class b():

#     def __init__(self):                    #INIT FUNCTION DIRECT CALL
#         print("B")
#     def display(self):
#         print("you are in class B")

# object = b()                    # B

#_______________________________________________________

# class a():

#     def __init__(self):
#         print("A")
#     def display(self):
#         print("you are in class A")

# class b(a):                    # (a) INHERIT

#     def display(self):
#         print("you are in class B")

# object = b()                # A


#____________________________________________________________

# class a():

#     def __init__(self):
#         print("A")
#     def display(self):
#         print("you are in class A")

# class b(a):

#     def __init__(self):
#         super().__init__()      # A
#         print("B")              # B

#     def display(self):
#         print("you are in class B")

# object = b()        #A ND B

#_______________________________________________________

# class a():

#     def __init__(self):
#         print("A")
#     def display(self):
#         print("you are in class A")

# class b(a):

#     def __init__(self):
#         super().__init__()
#         print("B")

#     def display(self):
#         print("you are in class B")


# class c():

#     def __init__(self):
#         print("C")
#     def display(self):
#         print("you are in class C")

# object = c()                  # C


#___________________________________________________

# class a():

#     def __init__(self):
#         print("A")
#     def display(self):
#         print("you are in class A")

# class b():

#     def __init__(self):
#         super().__init__()
#         print("B")

#     def display(self):
#         print("you are in class B")


# class c(a,b):

#     def __init__(self):
#         super().__init__()
#         print("C")
#     def display(self):
#         print("you are in class C")

# object = c()            #A AND C

#______________________________________________________________

class a():

    def __init__(self):
        print("A")
    def display(self):
        print("you are in class A")

class b():

    def __init__(self):
        super().__init__()
        print("B")

    def display(self):
        print("you are in class B")


class c(b,a):

    def __init__(self):
        super().__init__()
        print("C")
    def display(self):
        print("you are in class C")

object = c()            # A B  C
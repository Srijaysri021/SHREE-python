# THE WORD POLYMORPSHIM MEANS HAVING MANY FORMS . IN PROGRAMMING, POLYMORPSHIM MEANS THE SAME FUNCTION NAME 
# (BUT DIFFERENT SIGNATURES) BEING USED FOR DIFFERENT TYPES. THE KEY DIFFERENT IS THE DATA TYPES AND NUMBER OF ARGUMENTS 
# USED IN FUNCTION .



# def add(a=10):
#     print(a)

# add()        # 10



# def add(a=10):
#     print(a)

# add(50)       # 50



# def add(a,b):
#     print(a+b)

# add()             # typeError add() missing "a" and "b"


# def add(a,b):
#     print(a+b)

# add(10,20)           # 30


# def add(a,b,c):
#     print(a+b+c)

# add(10,20,30)       # 60


# def add(a,b,c=0):
#     print(a+b+c)

# add(10,20)            # 30
# add(10,20,30)         # 60  


#CreateCLASS called ANIMAL() with a method SOUND() that prints "ANIMAL MAKES A SOUNDS"
# CREATE A DERIVED CLASS CALLED DOG THAT INHERTIS FROM ANIMAL AND OVERRIDES THE SOUND () 
# METHOD TO PRINT "DOG BARKS" CREATE ANOTHER DERIVED CLASS CALLED BIRD THAT INHERTTS 
# FROM ANIMAL AND OVERRIDES THE SOUND () METHOD TO PRINT "BIRDS SING"

# class animal():
#     def sound (self):
#         print("ANIMAL MAKES A SOUND")

# a1 =animal()
# a1.sound()                 #ANIMAL MAKES A SOUND

# #_____________________________________________________________

# class animal():
#     def sound (self):
#         print("ANIMAL MAKES A SOUND")

# class dog(animal):                 #inherts class animal()
#     pass

# d1 =dog()
# d1.sound()                 #animal makes a sound

#____________________________________________________________

class animal():
    def sound (self):
        print("ANIMAL MAKES A SOUND")

class dog(animal):
    def sound(self):
        print("DOG BARK")


d1 = dog()
d1.sound()                  # dog barks

#____________________________________________________________


class animal():
    def sound (self):
        print("ANIMAL MAKES A SOUND")

class dog(animal):
    def sound(self):
        print("DOG BARK")

class bird(animal):
    def sound(self):
        print("BIRDS SINGS")

b1 = bird()
b1.sound()                # birds sing
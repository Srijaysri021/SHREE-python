# class company():
#     def __init__(self):
#         self.companyName = "GOOGLE"

# c1 = company()
# print(c1.companyName)           # Google

#____________________________________________

# class company():
#     def __init__(self):
#         self.companyName = "Google"

# c1 = company()
# c1.companyName = "gooooooooogle"
# print(c1.companyName)               # Goooooooooogle

# #_________________________________________________

# class company():
#     def __init__(self):
#         self.__companyName= "google"           # " __ "2underscore is private

#     def companyName(self):
#         print(self.__companyName)              # "__" child class is Public

# c1 = company()
# c1.companyName()          # google
# print(c1.companyName)     # error

#___________________________________________________

class company():
    def __init__(self):
        self.__companyName= "google"         # "__" private

    def companyName(self):
        print(self.__companyName)            # "__" public (child cls)

c1 = company()
c1.companyName()                             # google

#_______________________________________________________

class company():
    def __init__(self):
        self._companyName= "google"         # "__" private

c1 = company()
print(c1._companyName)                     # google


#________________________________________________________

class company():
    def __init__(self):
        self._companyName= "google"         # "__" private

class b(company):
    pass

b1 = b()
print(b1._companyName)

# public PROtect and private access modified . can we use this to achieve encapsulation


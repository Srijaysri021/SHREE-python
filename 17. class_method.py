# class laptop:
#     chargertype = "C -Type"

#     def __init__(self):
#         self.brand = " "
#         self.price = 1000

#     def setPrice(self,price):
#         self.price = price

#     def getPrice(self):
#         print(self.price)


# hp = laptop()
# hp.getPrice()                     # 1000


#_____________________________________________________

# class laptop:
#     chargertype = "C -Type"

#     def __init__(self):
#         self.brand = " "
#         self.price = 1000

#     def setPrice(self,price):
#         self.price = price

#     def getPrice(self):
#         print(self.price)


# hp = laptop()
# hp.setPrice (2000)
# hp.getPrice()                 # 2000

#______________________________________________________

class laptop:
    chargertype = "C -Type"

    def __init__(self):
        self.brand = " "
        self.price = 1000

    def setPrice(self,price):
        self.price = price

    def getPrice(self):
        print(self.price)

    def changeChargerType(cls):
        cls.chargertype = " B-Type"
        print("Charger Type Changed to B")


hp = laptop()
hp.setPrice (2000)
hp.getPrice()                              # 2000                

laptop.changeChargerType(laptop)           # B-Type ( C-Type changed Type changed B-Type)

#__________________________________________________________

class laptop:
    chargertype = "C -Type"

    def __init__(self):
        self.brand = " "
        self.price = 1000                      # INISTANCE METHOD

    def setPrice(self,price):
        self.price = price

    def getPrice(self):
        print(self.price)

    @classmethod                              # CLASS METHOD didnt class laptop.changeChargerType(laptop)
    def changeChargerType(cls):
        cls.chargertype = " B-Type"
        print("Charger Type Changed to B")      


hp = laptop()
hp.setPrice (2000)                            
hp.getPrice()                                # 2000

laptop.changeChargerType()                   

#___________________________________________________________________

class laptop:
    chargertype = "C -Type"

    def __init__(self):
        self.brand = " "
        self.price = 1000                      # INISTANCE METHOD

    def setPrice(self,price):
        self.price = price

    def getPrice(self):
        print(self.price)

    @classmethod                              # CLASS METHOD didnt class laptop.changeChargerType(laptop)
    def changeChargerType(cls):
        cls.chargertype = " B-Type"
        print("Charger Type Changed to B")
        
        
    @staticmethod                             # STATIC METHOD
    def info():
        print("this is laptop class")  


hp = laptop()
hp.setPrice (2000)                            
hp.getPrice()                                # 2000

laptop.changeChargerType()                   # Charger Type Changed to B
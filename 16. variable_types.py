class phone:
    def __init__(self,brand,price,chargertype):
        self.brand = brand
        self.price = price
        self.chargertype = chargertype

    def display(self):
        print("Brand :",self.brand)
        print("Price:",self.price)
        print("Chargertype :",self.chargertype)

samsung = phone("Samsung","20000","B-Type")
samsung.display()                                #brand : samsung
                                                 #price : 20000
                                                 #chargertype : B-Type

redmi = phone("Redmi","10000","C-Type")
redmi.display()                                  #brand : redmi
                                                 #price : 10000
                                                 #chargertype : C-Type

#__________________________________________________________

class phone:
    chargertype = "C-Type"
    def __init__(self,brand,price):
        self.brand = brand
        self.price = price

    def display(self):
        print("Brand :",self.brand)
        print("Price:",self.price)
        print("Chargertype :",self.chargertype)

samsung = phone("Samsung","20000")
samsung.display()                         #brand : samsung
                                          #price : 20000
                                          #chargertype : C-Type

redmi = phone("Redmi","10000")
redmi.display()                           #brand : redmi
                                          #price : 10000
                                          #chargertype : C-Type
 
oppo = phone("OPPO","25000")
oppo.display()                            #brand : OPPO
                                          ##price : 25000
                                          #chargertype : C-Type

#______________________________________________________________


class phone:
    chargertype = "C-Type"
    def __init__(self,brand,price):
        self.brand = brand
        self.price = price

    def display(self):
        print("Brand :",self.brand)
        print("Price:",self.price)
        print("Chargertype :",self.chargertype)


phone.chargertype = "B-Type"

samsung = phone("Samsung","20000")
samsung.display()                            #Brand : samsung
                                             #price : 20000
                                             #chargertype : B-Type

redmi = phone("Redmi","10000")
redmi.display()                              #Brand : redmi
                                             #price : 10000
                                             #chargertype : B-Type
oppo = phone("OPPO","25000")
oppo.display()                               #Brand : OPPO
                                             #price : 25000
                                             #chargertype : B-Type
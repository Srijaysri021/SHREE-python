# class dad():
#     def phone(self):
#         print("Dads Phone")


# class son():
#     def laptop(self):
#         print("Son's Laptop")

# sri = son()
# sri.laptop()               #'Son' laptop

#________________________________________________

# class dad():
#     def phone(self):
#         print("Dads Phone")


# class son():
#     def laptop(self):
#         print("Son's Laptop")

# sri = son()
# sri.phone()                   #ERROR , Becz 'son' object has no attribute 'phone'

#___________________________________________________
#________________* INHERITANCE________________________
# class dad():
#     def phone(self):
#         print("Dads Phone")


# class son(dad):
#     def laptop(self):
#         print("Son's Laptop")

# sri = son()
# sri.phone()                     # Dads phone

#________________________________________________________

# class dad():
#     def phone(self):
#         print("Dads Phone")

# class mom():
#     def sweet(self):
#         print("Mom sweet")


# class son(dad):
#     def laptop(self):
#         print("Son's Laptop")

# sri = son()
# sri.phone() 
# sri.sweet()             #ERROR , 'SON' object has no attribute 'SWEET'

#______________________________________________

#______________* MULTIPLE INHERITANCE____________    
# class dad():
#     def phone(self):
#         print("Dads Phone")

# class mom():
#     def sweet(self):
#         print("Mom sweet")           


# class son(dad,mom):
#     def laptop(self):
#         print("Son's Laptop")

# sri = son()
# sri.phone()                  # DADS PHONE
# sri.sweet()                  # MOMS SWEET             

#________________________________________________________

#__________* MULTI LEVEL INHERITANCE_______________________

# class grandpa():
#     def phone(self):
#         print("Grandpa Phone")


# class dad():
#     def money(self):
#         print("Dads money")

# class son():
#     def laptop(self):
#         print("Sons laptop")

# sri = son()
# sri.laptop()                #Sons laptop

#______________________________________________________________

# class grandpa():
#     def phone(self):
#         print("Grandpa Phone")


# class dad():
#     def money(self):
#         print("Dads money")

# class son():
#     def laptop(self):
#         print("Sons laptop")

# sri = son()
# sri.laptop()
# sri.money()                           #ERROR

#_______________________________________________________


# class grandpa():
#     def phone(self):
#         print("Grandpa Phone")


# class dad():
#     def money(self):
#         print("Dads money")

# class son(dad):
#     def laptop(self):
#         print("Sons laptop")

# sri = son()
# sri.laptop()                 #SONS LAPTOP
# sri.money()                  #Dads MONEY

#____________________________________________________

# class grandpa():
#     def phone(self):
#         print("Grandpa Phone")

# class dad():
#     def money(self):
#         print("Dads money")

# class son(dad):
#     def laptop(self):
#         print("Sons laptop")

# sri = son()
# sri.laptop()  
# sri.money()   

# jayakumar = dad()
# jayakumar.phone()                    #'dad' object has no attribute 'phone'

#__________________________________________________________

# class grandpa():
#     def phone(self):
#         print("Grandpa Phone")

# class dad(grandpa):
#     def money(self):
#         print("Dads money")

# class son(dad):
#     def laptop(self):
#         print("Sons laptop")

# sri = son()
# sri.laptop()             #SONS LAPTOP
# sri.money()              #DADS MONEY

# jayakumar = dad()
# jayakumar.phone()        #GRANDPA PHONE

#_________________________________________________________________

# class grandpa():
#     def phone(self):
#         print("Grandpa Phone")

# class dad(grandpa):
#     def money(self):
#         print("Dads money")

# class son(dad):
#     def laptop(self):
#         print("Sons laptop")

# sri = son()
# sri.phone()             # "GRANDPA PHONE , this method called multi level inheritance

#______________________________________________________________
#__________________HIERAECHICAL INHERITANCE____________________

# class dad():
#     def money(self):
#         print("Dads Money")


# class son1():

# class son2():

# class son3():

#______________________________________________________________

# class dad():
#     def money(self):
#         print("Dads Money")


# class son1(dad):

# class son2(dad):    

# class son3(dad):
    

#___________________________________________________________________
#_____________________* HIERARCHICAL INHERITANCE___________________

# class dad():
#     def money(self):
#         print("Dads Money")


# class son1(dad):
#     pass

# class son2(dad):
#     pass

# class son3(dad):
#     pass

# sri = son2()
# sri.money()             #Dads money

#___________________________________________________________

# class dad():
#     def money(self):
#         print("Dads Money")

# class land():
#     def important(self):
#         print("IMPORTANCE LAND")


# class son1(dad,land):
#     pass

# class son2(dad):
#     pass

# class son3(dad):
#     pass

# sri = son2()                  
# sri.money()                      # DADS MONEY

# karthi = son1()
# karthi.important()               # IMPORTANCE LAND

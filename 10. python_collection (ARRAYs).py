## PYHTON COLLECTION 
# There are 4 types data collection in a pyhton programming language

                 # LIST
                 # TUPLE 
                 # SET
                 # DICTIANORY

#LIST = list is a collection which is ordered and changeble , allow duplicate members

#TUPLE = tuple is a collection which is ordered and unchangeble , allow duplicate members

#SET = set is a collection which is unordered and unchangeble and unindexed , no duplicte members
#  
#DICTIONARY = dictionary is a collection which is ordered ** and changeble , no duplicate members.


#________________   LIST = insert(), append(), extend(), pop()  ____________________________________________
 
#a = []       # this is list 

# a = [1,2,3,4,5,6]

# a.append(7)            
# a.append(True)        # boolean value 
# a.append("Shree")     # string value
# a.append(6)           # dupicate value 
        
# print(a)              # [1,2,3,4,5,6,7, True, 'Shree', 6]
# print(type(a))        # <class 'list'>

# a.insert(0,11)        # Insert key
# print(a)              # [11,1,2,3,4,5,6,7, True, 'Shree', 6]

# a[1]=12
# print (a)             # [11,12,2,3,4,5,6,7, True, 'Shree', 6]

# a.pop(5)                # Remove key
# print(a)                # [1,2,3,4,5]

# a.pop()                 # last data remove
# a.pop()                 # last data remove
# print(a)                # [1,2,3]

#a = [1,2,3,4,5,6]
# b= [10,11,12]
# a.extend(b)               # Extend key 
# print(a)                  # [1,2,3,4,5,6,10,11,12]


#_____________________   TUPLE   _______________________#

# a =()     # this is tuple 

# a = (1,2,3,4,5,6)
# a[0]=10               
# tuple object does not support items assignments

# a = (1,2,3,4,5,6)     #tuple
# b = list (a)          # casting tuple to list format / tuple convert to list 
# print(a)              #(1,2,3,4,5,6)
# print(b)              #[1,2,3,4,5,6]

# b.pop()
# print(b)              #[1,2,3,4,5]


#______________________   SET =  add(), update(), remove(), pop()      ___________________________

#a = {}     # this is SET

# a = {1,2,3,4,1}
# a[0] = 10
# SET object does not support item assignment

# a = {1,2,3,4,1}               
# print(a)                                   # set remove dupicate value 1 is 2 timea in dataset       

# a.update([4,5],["shree"],("shree"))         
# print(a)                                   # {1,2,3,4,5,'h','r','e','shree','s'} 

# a.add(10)                   
# print(a)                    #{1,2,3,4,10}

# a.remove(4)                 # remove current dataset 4
# print(a)                    # {1,2,3,10}

# a.pop()                     # SET are unordered remove dataset
# print(a)                    # {2,3,10}


#_________________________   DICTIONARY   __________________________

# a = { "name" : "sridhar"}
# print(a)                      # {'name : 'sridhar'}

# a = {
#      "name" : "sridhar",
#      "age" : "28",
#      "location" : "Pondicherry",
#      "student" : ["Bala","Kalai"]
#      }

# print(a)           # {'name': 'sridhar', 'age': '28', 'location': 'Pondicherry', 'student': ['Bala', 'Kalai']}


# a = {
#      "name" : "sridhar",
#      "age" : "28",
#      "location" : "Pondicherry",
#      "student" : ["Bala","Kalai"]
#      }
# print(a)

# print(a.keys())              # (['name', 'age', 'location', 'student'])
# print(a.values())            # (['sridhar', '28', 'Pondicherry', ['Bala', 'Kalai']])



a = {
     "name" : "sridhar",
     "age" : "28",
     "location" : "Pondicherry",
     "student" : ["Bala","Kalai"]
     }


# a["color"] ="red"
# print(a)


# a["age"]=30
# print(a)                            #{'name': 'sridhar', 'age': 30, 'location': 'Pondicherry', 'student': ['Bala', 'Kalai']}


# a.update({"age":40})
# print(a)                    # age 40 in dataset

# a.pop("age")
# print(a)                      # dictionary data set "age"is delete

del a["age"]
print(a)                       # dictionary dataset "age" is delete

del a 
print(a)                       # total dataset is deleted

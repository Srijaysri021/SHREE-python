# i=0
# while (i==0):
#      print(i)     # whileloop is not end 0 continue....0


# i=0
# while (i==0):
#     print(i)       # 0
#     i=i+1


# i=1
# while (i<6):
#     print(i)     # whileloop is not end 1 continue...1



# 1. PRINT A NUMBER FROM 1 TO 5 USING WHILE LOOP ?



# i=1
# while (i<6):      # 1
#     print(i)      # 2
#     i=i+1         # 3
                    # 4
                    # 5



# 2. WRITE A LOOP STATEMENT TO PRINT THE FOLLOWING SERIES 10,20,30,40,50,....200 ?


# i=10                  # 10
# while (i<=200):       # 20
#     print(i)          # 30   
#     i = i + 10        # 40
                        # upto  200

# i=10                  
# while (i<=200):       
#     print(i,end=" ")      # 10 20 30 40 . . . . . . .upto 200    
#     i = i + 10



#3. WRITE A PROGRAM TO PRINT FIRST 10 NATURAL NUMBERS IN REVERSE ORDER ? 

# i=10
# while ( i > 0 ):
#     print(i,end=" ")   # 10 9 8 7 6 5 4 3 2 1
#     i = i - 1

 

#4. WRITE A PROGRAM TO FIND THE FACTORIAL OF A NUMBER?

# 5 = 5 * 4 * 3 * 2 * 1
# 3 = 3 * 2 * 1                     # THIS IS FACTORIAL
# 2 = 2 * 1

i = 3                            # i = 2                     # i = 1                        # i = 0
fact = 1                         # fact = 3                  # fact = 6                     # fact = 6

while (i > 0):                   #True                       #True                          #True                      #False
    fact = fact * i              #fact = 1 * 3               #fact = 2 * 3                  #fact = 6 * 1              #fact = 6
    i = i - 1                    #i = 3 - 1                  # i = 2 - 1                    # i = 1 - 1                # i = 0
                                 # loop continue ...         # loop again continue ...      # loop again continue...   # loop stopped
print(fact)
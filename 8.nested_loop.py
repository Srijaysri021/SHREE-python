# for i in range(1,4):
#     for j in range(1,3):
#         print(j,"Apple")


# for i in range(1,3):
#     print("week :",i)
#     for j in range (1,4):
#         print("day :",j)




#********* RIGHT TRIANGLE STAR PATTERN ********

# for i in range(5):
#     print(i)

# # for i in range(5):
# #     print("*")

# for i in range(5):
#     print(""
#     "*",end="")

# for i in range(5):
#     print("*",end="|")


# for i in range(1,6):                 #1
#     print()                          #12
#     for j in range(1,i+1):           #123
#         print(j,end="")              #1234
                                       #12345



#####################      RIGHT TRIANGLE STAR PATTERN        ###############

# for i in range(1,6):                   # *
#     print("*" *i)                      # **
                                         # ***
                                         # ****
                                         # *****

####################       SQUARE STAR PATTERN         ########################

# for i in range(5):                     # *****
#     print("*" *5)                      # *****
                                         # *****
                                         # *****
                                         # *****

####################      PYRAMID STAR PATTERN          #######################

# for i in range (1,6):
#     print(" "*(5-i)+"*" *(2*i-1))

###################       DIAMOND STAR PATTERN          ########################## 

n = 5

#UPPER HALF
for i in range (1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))

#LOWER HALF
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))
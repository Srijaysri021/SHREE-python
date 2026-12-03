# #1. get input for number A and B.                 ##FORLOOP
# #PRINT the number between A and B.
# #SAMPLE INPUT : a=8, b=15

# # a = int(input("A:"))
# # b = int(input("B:"))
# # for i in range(a+1,b):
# #     print(i)                               # SAMPLE output is 9 10 11 12 13 14




# # 2. print "EVEN" numbers between 1 to 10

# # for i in range(1,11):
# #     if(i%2==0):
# #         print(i)                            # SAMPLE output : 2,4,6,8,10




# # 3. Count the number of "EVEN" numbers between 1 to 5

# # count=0

# # for i in range(1,5):
# #     if(i%2==0):
# #         count=count+1
# # print(count)                                  # SAMPLE output is 2




# # 4.count  the number  of "EVEN" and "ODD" number  between 1 to 10    and print it 

# # e_count= 0
# # O_count= 0

# # for i in range(1,11):
# #     if(i%2==0):
# #         e_count=e_count+1
# #     else:
# #         O_count=O_count+1

# # print(e_count)
# # print(O_count)                                 #SAMPLE output is EVEN: 5 and ODD: 5



# #5. count  the number which are  divisible by 3 and 5. range 1-100.

# count=0
# for i in range(1,101):
#     if(i%3==0 and i%5==0):
#         count=count+1
# print(count)                                     # output is 6


# 6. write the program  to compute the sum of the 5 natural numbers

# sum =0
# for i in range (1,6):
#     sum = sum + i
# print(sum)              # OUTPUT is 15


# #7. write a program to read 5 number  from the keyboard  and find  their  sum  and average .

# a=[]
# a.append(10)
# a.append(20)
# a.append(30)
# a.append(40)
# b=int(input())       just list 
# a.append(b)
# print(a)


# a =[]
# print("Enter 5 Numbers:")
# for i in range(5):
#     num = int(input("Enter num"+str(i+1)))
#     a.append(num)
# print(a)

# sum =0
# for i in a:
#     sum = sum + i
# print(sum)

# average = sum / 5

# print ("Sum:", sum)
# print("Average:",average)




# #8. write a program to display n term of natural numbers and their sum 
# #test data : 7

# # n = int(input("Enter n:"))

# # sum=0

# # for i in range (1,n+1):
# #     print(i,end=" ")
# #     sum = sum + i

# # print()
# # print("Sum =",sum)



# #9. write  a program to display the cube of the number up to an integer.
# # test data : 
# # input number  of terms :5


# n=int(input("Enter n:"))

# for i in range (1, n+1):
#     cube = i*i*i
#     print(i,cube)
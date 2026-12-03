# 1.Get input for variable mark. IF mark>35. print pass. else Print Fail. # MARK:34

#  mark=int(input("Enter a mark :"))
#  if(mark>35):
#     print("PASS")
#  else:
#     print("FAIL")



# 2.Get input for variable income. IF income is greater than 7000 scholarship is avaiable. else not eligible for scholarship. # Income 7200


# income=int(input("Income:"))
# if(income>7000):
#     print("Not Eligiable for Scholarship")
# else:
#     print("Eligiable for Scholarship")



# 3.Get input for a number and check wheater it is divisible by both 3 and 5 or not. IF yes then print.
# the number is divisible by 3 and 5 ELSE print the number is not divisible by 3 and 5.

# a=int(input("Enter a Number:"))
# if(a%3==0):
#     print("Divisible by 3")
# else:
#     print("Not Divisible By 3")


# a=int(input("enter a Number:"))
# if(a%3==0 and a%5==0):
#     print("Divisible by 3 and 5")
# else:
#     print("Not Divisible By 3 and 5")


# 4. Get input for a number and find it is even or odd.

num=int(input("Enter a Number:"))
if(num%2==0):
    print("Even")
else:
    print("Odd")


# 5. Get input for score out of 100.
#  if score is < 35="POOR Student"
#  if score is > 35 but < 70 = "AVERAGE Student"
#  if score is > 70 = " GOOD Student"


# score=int(input("Enter a Score:"))
# if(score < 35):
#     print("Poor Student")
# if(score > 35 and score < 70):
#     print("Average Student")              
# if(score > 70):
#     print("Good Student")



# score=int(input("Enter a Score:"))
# if(score < 35):
#     print("Poor Student")
# elif(score > 35 and score < 70):
#     print("Average Student")
# else:
#     print("Good Student")



# score=int(input("Enter a Score:"))
# if(score < 35):
#     print("Poor Student")
# elif(score > 35 and score < 70):
#     print("Average Student")
# elif(score > 70 and score < 100):
#     print("Good Student")
# else:
#     print("Invalid Number")


# 6. Make a Mini Calculator
#  get input for 2 number a and b 
#  get input from user wheather to add/sub/mul/div
#  if user selects add then add the two number and print the result

# a=int(input("A:"))
# b=int(input("B:"))
# operation = input("add/sub/mul/div:")
# if (operation=="add"):
#     print(a+b)
# elif (operation=="sub"):
#     print(a-b)
# elif (operation=="mul"):
#    print(a*b)
# elif (operation=="div"):
#    print(a/b)
# else:
#     print("Invalid Operation")


# 7. get a input for score percentage . only if the percentage is greater than 70, get input for his name,Age,department,location. 
# then print you are eligible , if not print you are not eligible


# score=int(input("Score Percentage:"))
# if(score >=70):
#     print("You are Eligible")
# else:
#     print("You are Not Eligible")



# score=int(input("Score Percentage:"))
# if(score >=70):
#     name=input("Enter Your Name:")
#     age=input("Enter Your Age:")
#     department=input("Enter Your Department:")
#     Location=input("Enter Your Location:")
#     print("You are Eligible")
# else:
#     print("You are Not Eligible")


# 8. get input for salary and age
# if salary greater than or equal to 20,000 or age less than or equal to 25,
# get input for required loan amount. if not print "you are not eligible for loan"
# if required loan amount is less than or equal to 50,000 print "you are eligible for loan"
# if it is greater than 50,000 print maximum loan amount is 50,000.

#  salary=int(input("Salary:"))
#  age=int(input("Age:"))
#  if(salary >=20000 or age <=25):
#      loan=int(input("Loan:"))
#      if(loan >    50000):
#          print("Maximum Loan Amount is 50000")    
#      else:
#          print("Your Eligible for Loan")
#  else:
#      print("You are Not Eligible for Loan")


# 9. Get input for 5 subjects marks. add all of it, and find average.
 #if average mark is less than 35. print "additional class is requried" else print "you are good to go"   

tamil=int(input("Tamil:"))
english=int(input("English:"))
maths=int(input("Maths:"))
science=int(input("Science:"))
social=int(input("Social:"))
marks=(tamil+english+maths+science+social)/5
if(marks<35):
     print("Additional Class is Required")
else:
     print("You are Good to Go")


#10. given an integer ,n, perform the following conditional actions: 
# if n is odd, print "Weird"
# if n is even and in the range 2 to 5, print "Not Weird"
# if n is even and in the range 6 to 20, print "Weird"
# if n is even and > 20, print "Not Weird"


n=int(input("Enter a Number:"))
if(n%2==0):
    if(n>=2 and n<=5):
        print("Not Weird")
    elif(n>=6 and n<=20):
        print("Weird")
    elif(n>20):
        print("Not Weird")
    else:
        print("Not Weird")

else:
    print("Weird")
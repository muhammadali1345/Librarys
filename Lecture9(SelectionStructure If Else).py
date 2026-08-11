

#Example 1
# x = input("Enter a number :")
# by default the type returned by input() is string ,so dont forget 
# x = int(x)
# if(x%2 == 0):
#     print("Even")
# else:
#     print("Odd")
# print("Bye")

#Example 2
# a = 5 
# b = 10
# if(a>b):
#     print("a is greater than b")
#     print("i'm in if blocl")
# else:
#     print("a is smaller than b.")
#     print("i'm in else Block")
# print("i'm neither in the if block,nor in the else block")

#Example 3

# age = int(input("Enter a Number:"))
# if(age>18):
#     print("You can Enter")
# else:
#     print("go see meat loaf")
# print("Move")

#C.Python Ternary Operator
#Example 1

# age = int(input("Enter a Number :"))
# rv = "adult" if age>18 else "underAge"
# print(rv)
#Ternary Operator
# age = int(input("Enter a Number :"))
# rv1 = "You can enter " if age>18 else "go see meat loaf"
# print(rv1)

#Nested if Else statement

#Example 1
# age = float(input('Enter a number:'))
# if(age>=18):
#     rv = (input("Do You have an ID card: "))
#     if(rv == "Y" or rv == "y"):
#         print("Welcome You can vote")
#     else:
#         print("Since you donot have CNIC,so you cannot vote.")
# else:
#     print("You are too young to vote:")

#Example 2
#If Elif Else

# y = int(input("Enter Your Subject Marks :"))
# if(y>=90):
#     print("Letter Grade A+")
# elif(y>=80 and y<90):
#     print("Letter Grade A-")
# elif(y>=75 and y<80):
#     print("Letter Grade B+")
# elif(y>=70 and y<75):
#     print("Letter Grade B-")
# elif(y>=60 and y<70):
#     print("Letter Grade C")
# else:
#     print("Bad Grade")

#Pass Statement(Do Nothing)
# A Simple Example of pass
# x = 7
# if(x>0):
#     pass
# print("i will place code when the condition is True ,later :")
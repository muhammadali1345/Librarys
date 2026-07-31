#Loops are repetitions structure

# A. Basic while loop

#Example 1
# num = 0
# while num < 7:
#     print(num)
#     num = num +1
# print("Bye-Bye")


#Example 2  Calculate 100th factorial
num = 5
i = 1
result = 1

while i <= num:
    result *= i
    i += 1
print(result)
#Example 3: input number from user and compute the sum 1+2+3+4+......+n

# n = int(input("Enter a Number :"))
# sum = 0
# i = 1
# while (i<=n):
#     #print('sum',sum)
#     sum = sum + i
#     #print("updated sum ",sum)
#     i = i+1 #update counter
#     #print("Counter :",i)
# print("The sum is :", sum)

#Example 4 while loop iterates over the elements until a certain is met
# list1 = ['Learning', 'is', 'fun', 'with', 'Kiran Khursheed']
# ctr = 0
# while(ctr < len(list1)):
#     print(list1[ctr])
#     ctr += 1

# print(list1)

# Example 5: Using iterables inside a while loop expression
# mylist = ['Kiran', 'Khursheed','Aqsa', 'Sana']
# print("mylist before the loop: ", mylist)

# x = 1
# while mylist:   #you read it as while there exist elements in the iterable mylist do following
#     print("This is iteration number: ", x)
#     x += 1
#     mylist.pop()   # removes the right most value from the iterable mylist each time it is called
    
# print("mylist after the loop: ",mylist)

# Example 6: Print Fibonacci series
# n = int(input("Enter count of fibonacci numbers you want to print: "))
# i = 1
# if n<1:
#     fib = []       # In case user enter <0, the list is empty
# elif n==1:
#     fib = [0]      # If user enters 1, the list has the first fibonacci number
# elif n==2:
#     fib = [0, 1]   # If user enters 2, the list has the first two fibonacci numbers
# elif n > 2:
#     fib = [0, 1]   # if n>2, then we need to enter in while loop to compute the rest of the fibonacci numbers
#     while (i < n-1):
#         fib.append(fib[i] + fib[i-1])
#         i += 1
# print("Required Fibonacci series: ", fib)

# B.Nested while Loop
#Example 1

# # Example 1: A while loop nested inside another while loop
# Note the inner while loop works on a list that is declared again and again inside the outer loop
# a = [1,2,3,4,5]
# while (a):
#     print("Outer: ", a.pop())
#     b = ['Kiran', 'Khursheed']
#     while (b):
#         print("\t Inner: ", b.pop())

# print("After both the loops end")
# print("a= ", a)
# print("b= ", b)

# A. infinite loop and break statement:

#Using break statement(its break all the loop)

# n= 0
# while(True):
#     n = n + 1
#     if(n == 5):
#         break
#     print(n)
# print("outside loop")

#using continue statement (its skip current loop but loop run)

# n = 10
# while n > 0:
#     n = n - 1
#     if(n == 5 or n == 7):
#         continue
#     print(n)

# FOR Loop
#b. Basics of  For loop with list
#Example: The `else` block will execute only when the loop condition becomes false
# n = 5
# while n > 0:
#     n = n - 1
#     print(n)
# else:
#     print("Loop is finished")
# print("outside loop")

# #Example 1
# mylist = ['kiran','Khursheed','Aqsa','Sana','Wajeeha','Basirat','Hrm']

# for i in mylist:
#     print(i.upper())
# print("ELements of mylist exhausted  and next () returned stop iteration")

# Example 5:  Iterating through a dictionary keys
# d1 = {
#     'Name': 'Kakamanna', 
#     'Gender': 'Male', 
#     'Age': 23, 
#     'Height': 6.1, 
#     'Occupation': 'Student'
# }
# print("Iterating through dictionary keys:")
# for i in d1:
#     print(i)
    
# print("Another way of iterating through dictionary keys:")
# for i in d1.keys():
#     print(i)

#Using range() Function in for loops
# a = range(5)
# for i in a:
#     print(i)

# x = int(input("Enter a Number :"))
# for i in range(1,11):
#     print(x ," X ", i , "=", x*i)

#enumerate Function in For loop
#Example 1
# mylist = ['kiran','Khursheed','Aqsa','Sana','Wajeeha','Basirat','Hrm']
# print(list(enumerate(mylist)))

#Example 2 

# friends = ['kiran','Khursheed','Aqsa','Sana','Wajeeha','Basirat','Hrm']
# for i,name in enumerate(friends):
#     print("The value at position {} is {} {} .".format(i,name,friends[i]))

# d. use break and continue statement inside a for loop

# Functions in Python

# SUM FUNCTION
# def func(a, b):
#     c = a + b
#     return
# rv = func(2,4)
# print(rv)

# MAKE LEN FUNCTION
# def mylen(a):
#     count = 0
#     for i in a:
#         count +=1
#     return count
# str1 = [1 ,2 ,6]
# count_of_list = mylen(str1)
# print(count_of_list)

# Example 2
# def func(a):
#     count = 2
#     count = count + a
#     return count


# b = int(input("Enter a number:"))
# c = func(b)
# print(c)

# b. Docstring inside a function
# defining a function
# def func1():
#     """ This is a docstring that describes what the function do
#         It simply display a welcome message"""
#     print("Welcome to Learning Functions in Python")

# calling a function
# func1()

# We can access the docstring using the built-in command __doc__. 
# Any identifier that starts with a double underscore is a Python builtin command
# func1.__doc__

# Returning multiple values from a function
# def func():  
#     str1 = "hello"
#     str2= "bye"
#     return str1, str2

# #calling a function
# rv1, rv2 = func()
# print(rv1)
# print(rv2)

# rv = func()
# print(type(rv))
# print(rv)


# A function that is passed two numbers and it returns their sum
# def mysum3(a, b):  
#     """Calculates and return the sum of two numbers.
#     Arguments:
#        a - First number 
#        b - Second number
#     """
#     total = a + b
#     return total

# #calling a function
# a = 10 
# b = 15
# rv = mysum3(a, b)
# print(a, " + ", b, " = ", rv)

# A function that receives a list and 
# returns a Number data type containing sum of squares of its elements 

# def sumofsquares(l1):
#     rv = 0
#     for i in l1:
#         rv = rv + i*i
#     return rv

# #calling a function
# list1 = [1, 2, 3] 
# rv = sumofsquares(list1)

# print("Sum of Square of List elements are: ", rv)
# print("Return type = ", type(rv))

# A function that receives a list and returns a List data type containing sub-list containing even numbers
# def filter_even(number_list):
#     result_list = []
#     for number in number_list:
#         if (number % 2 == 0):
#            result_list.append(number)
#     return result_list
# even_list = filter_even([1, 2, 3, 4, 5, 6, 7])
# even_list
# print(type(even_list))
# print(even_list)

# #Selection sort
# def selection_sort(lst):

#     n = len(lst)

#     for i in range(n):

#         min_index = i

#         for j in range(i + 1, n):

#             if lst[j] < lst[min_index]:
#                 min_index = j

#         lst[i], lst[min_index] = lst[min_index], lst[i]

#     return lst


# numbers = [64, 25, 12, 22, 11]

# print(selection_sort(numbers))


# A dictionary_based chatbot that responds to certain keywords
# def simple_bot(message):
#     responses = {
#         "Ali":"Muhammad Ali",
#         "Anas":"Anas Shoukat",
#         "Kiran":"Kiran Khursheed",
#         "How are You":"Im ok",
#         "Pyhton":"Python is awesome"
#     }
#     message = message.lower()
#     return responses.get(message,"i don't understand thtat")

# print(simple_bot(input("Please ask anything :")))
# print(simple_bot(input("Tell me about Python :")))
      
# %load cmd_arg1.py
# Python script to demonstrate command line arguments



# ADVANCE FUNCTIONS

# Lamda Function (A small anonymous funtion)
# square = lambda x: x ** x

# print(square(5))
# print(type(square(5)))

# mynum = lambda a,b:a + b

# print(mynum(4,2))

# Example 3
# mysum = lambda a,b,c : a+b+c
# mysub = lambda a,b,c : a - b - c
# mymul = lambda a,b,c : a * b * c
# mydiv = lambda a,b,c : a / b / c
# def mycalc(op,a,b,c):
#     return op(a,b,c)

# rv1 = mycalc(mysum,3,6,7)
# rv2 = mycalc(mysub,3,5,7)
# rv3 = mycalc(mymul,3,9,7)
# rv4 = mycalc(mydiv,3,3,7)

# print(rv1,rv2,rv3,rv4)

# Example 4
# mylist = [5, 7, 2, 6, 9]

# mylist_squared = []    # create an empty list
# for a in mylist:
#     mylist_squared.append(a**2)   # append new item at the end of the newly created list

# print("Original list: ", mylist)
# print("List with items squared: ", mylist_squared)

# Eample of MAP FUNCTION(Let us use Lambda Function as key argument to map() function to perform the above task)
# mylist = [5, 7, 2, 6, 9]

# def sqr(x):
#     return x ** 2

# map_object = map(sqr, mylist)

# mylist_squared = list(map_object)

# print("Original list: ", mylist)
# print("List with items squared: ", mylist_squared)




# Example of map function using lambda
# mylist = [5, 7, 2, 6, 9]


# map_object = map(lambda x : x*x ,mylist)

# mylist_squared = list(map_object)

# print("Original list: ", mylist)
# print("List with items squared: ", mylist_squared)


# Exapme (use upper case using MAP(Lambda function))
# a = "muhammad ali"
# b = list(map(lambda a : a.upper(),a))
# print(b)

# Example 3 use map on 2 list 
# mylist1 = [4, 8, 3, 2]
# mylist2 = [3, 1, 2, 6]

# rv1 = list(map(lambda a,b : a+b ,mylist1,mylist2))
# print(("Sum of two lists :"), rv1)

# Example 1
# using filter()
# None Function returns truthy values

# mylist = [5, 0, -3, {}, False, 0.0, True, 9, 0j, (), None, 8]

# result = filter(None, mylist)
# print(result)
# print(list(result))


# Suppose we want to extract even numbers from a list

# numbers = [1, 5, 4, 6, 8, 11, 3, 12]

# result = list(filter(lambda x : x%2==0,numbers))

# print("Even numbers in the list are: ", result)


# #Suppose we want to extract negative numbers from a list
# numbers = [25, -3, -8, 17, 3, 8, -3, 6, -7, 0]

# result = list(filter(lambda y : y<0 ,numbers))

# print("Negative numbers in the list are: ", result)

# Suppose we want to extract vowels from a list of alphabets

# characters = ['i', 'z', 'b', 'a', 'd', 'f', 't', 'e','w', 'x']

# vowels = ['a', 'e', 'i', 'o', 'u']
    
# result = filter(lambda x: x in vowels, characters)

# result = list(result)    
# print("Vowels in the list are: ", result)



# REDUCE FUNTCTION IN ADVANCE PROGRAMMING
# a. Example 1:
# Suppose given a list of numbers and we want to get the accumulative sum of all the numbers in that list

# Option 1: We can do this using a simple loop

# numbers = [47, 11, 42, 13]
# total = 0

# for i in numbers:
#     total += i

# print(total)

# ption 2: We can do this using reduce() function and passing an appropriate regular function as its first argument. Remember this has to be a function that receives two arguments

# #Example: Note the call to reduce(), 
# # applies myadd() to the items in the numbers list to compute their accumulative sum    

# from functools import reduce
# def myadd(a,b):
#     return a+b

# numbers = [47, 11, 42, 13]

# rv = reduce(myadd, numbers)
# print(rv)


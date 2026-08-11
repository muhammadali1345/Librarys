# A = "Michael Jackson is the best"
# B = A.replace("Michael", "janet")
# print(B)


# text = "i love python programming"
# text = text.replace("python","java")
# print(text)

# text1 = "Python is Fun"
# text1 = text1.replace(" ","_")
# print(text1)

# text2 = "Hello World"
# text2 = text2.replace(" ","")
# print(text2)

# text3 = "banana"
# text3 = text3.replace("a","@")
# print(text3)

# text4 = "Hello World"
# text4 = text4.replace("o","0")
# print(text4)

# text5 = "Programming"
# #Chaining method
# text5 = text5.replace("o","*").replace("a","*").replace("i","*")
# print(text5)

# text6 = "Ali love python programming"
# text6 = text6.replace("Ali","Muhammad Ali")
# print(text6)

# text7 = "aaaa"
# text7 = text7.replace("a","ab")
# print(text7)

# g = "Mary had a little lamb Little lamb, little lamb Mary had a little lamb \
# Its fleece was white as snow And everywhere that Mary went Mary went, Mary went \
# Everywhere that Mary went The lamb was sure to go"
# print(g.find("snow"))
# pattern =g.replace("Mary","Bob")
# print(pattern)

# pattern1 = g.replace(",",".")
# print(pattern1)




#FIND METHOD
#The str.find() method is used to find a substring from within a string, which returns the first index at which a substring occurs in a string. If no instance of the substring is found, the method returns -1.
#Syntax:  
#       str.find(substring, start, end)


#EXAMPLE 1
#where - substring is what we are searching for, - start is the index from where we want to start searching (default value is 0) - end is the index where we want to stop our search (default value is len(str) -1
str1 = 'LearningAdvancedPythonProgramming'
# print(str1.find('Learn'))


# str1 = 'LearningAdvancedPythonProgramming'
# print(str1.find('Learn'))
# print(str1.find('Python'))


# print(str1.find('S',2)) # second argument starts searching from that index
# print(str1.find('s',2)) # case sensitive

# print(str1.find('S',0, 4)) # third argument stops searching uptill that index
# print(str1.find('S',0, 5))



#The str.format() method
# #Example 1:
# age = 51;    name="Kakamanna"

# print("Mr. {}, you are {} years old." .format(name, age))


#Example 2:
# name="Hadeed Butt"
# cost = 100
# discount = .2
# bill = cost - cost * discount

# print("Mr. {2}, your total cost is {1}, percentage discount is {3}, and bill is {0}" 
#       . format(bill, cost, name, discount))
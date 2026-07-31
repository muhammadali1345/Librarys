#The str.split() method splits a string into a list of strings at every occurrence of space character by default. You may pass a parameter sep='i' to split method to split at that specific character instead.

# str1 ='Learning is fun with Kiran khursheed'
# rv = str1.split("u")
# print(rv)

 #string splitting is a technique used to break a string into smaller parts based on a specified delimiter. In Python, you can use the split() method to split a string into a list of substrings. By default, the split() method uses whitespace as the delimiter, but you can specify any character or substring as the delimiter. Here's an example:
# buffer = "     I am the best   "
# rv = buffer.split()
# print(rv)

#srring stripping is a technique used to remove leading and trailing whitespace characters from a string. In Python, you can use the strip() method to remove whitespace from both ends of a string, lstrip() to remove whitespace from the left end, and rstrip() to remove whitespace from the right end. Here's an example:
# buffer = "   I am the best   "
# rv = buffer.strip()
# print(rv)
# print(buffer.lstrip())
# print(buffer.rstrip())

#Example 3
# str1 = '''Learning 
# i
# s fun w
# i
# th Kiran Khursheed'''
# rv = str1.split('i')
# print(rv)
# print(type(rv)) 



#The sep.join(list) method is passed a list/iterable as parameter and is called on a separater character. It joins the strings inside the list to a single string and returns
#Syntax   (separator.join(iterable))
# words = ["Data", "Analysis", "Course"]

# result = " ".join(words)

# print(result)

# mylist = ['Learning', 'is', 'fun', 'with', 'Kiran']

# #Note the separator is space character
# mystr = ' '.join(mylist)

# print(mylist, type(mylist))
# print(mystr, type(mystr))

# mylist = ['Kiran', 'Khursheed', 'Aqsa', 'Sana', 'Wajeeha', 'Basirat','Hrm']

# #Note the separator is hash character
# mystr = '#'.join(mylist)

# print(mylist, type(mylist))
# print(mystr, type(mystr))


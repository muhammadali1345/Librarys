# List is Mutable

# fruit = ['banana','apple','orange']
# print(fruit[0])
# print(fruit[1])
# print(fruit[2])

# NO :2
# x = [1,2,3]
# y = [1,2,3]
# print(id(x),id(y),x is y, x==y)

# NO:3
# a = [1,2,3]
# b = [2,3,1]
# print(id(a),id(b))
# print(a is b)
# print(a == b)

# NO:4
# numbers = [10,20,30,40,50]
# print(numbers)
# print(id(numbers))
# numbers[2] = 555
# print("numbers:",numbers)
# print(id(numbers))#id remain unchanged


# NO :5
# names = ["Ali","Anas","Hammad","Hammad","Anas","Ali",]
# print(names)

# list1 = ["Kiran", 90 , 5.5 ,[10,"Khursheed"]]
# print(list1[3])

# # #accessing Nested list element
# print(list1[0][2])
# print(type(list1[3][1]))
# print(list1[3][1])
# print(list1[3][1][4])

# Negative indexing
# NO: 6
# L = ["Micheal Jackson",10.1,1982]
# print(L[0])
# print(L[-3])
# print(L[1])
# print(L[-2])
# print(L[2])
# print(L[-1])


# L = ["Micheal Jackson", 10.1 , 1982, "MJ",1]
# print(L[3:])
# print(L[5:])

# Add some element to the end of an exisiting list using concatination

# a = [1,2,3]
# b = a + [4,5]
# c = [0]+ b
# print(a)
# print(b)
# print(c)

# Concatination of string and multiply by 3
# food_item1 = ['fruits','bread',"veggies"]
# food_item2 = ['meat','spices','burger']
# final_food = food_item1 + food_item2
# print(final_food)
# final_food1 = final_food * 3
# print(final_food1)

# Concatinate two hetergenios Lists
# list1 = [2.3,4,'hello']
# list2 = [34,43.2,'bye']
# list3 = list1 + list2
# print(list3)

# replacing element in list (updating)

# mylist = ['data science','nachine learning',2,3,5]
# mylist[0] = 'English'
# mylist[1] = 'urdu'
# print(mylist)

# #Two elements replacing by one element by slicing
# mylist1 = ['data science','machine learning',2,3,5]
# mylist1[0:2] = ["BIG DATA"]
# print(mylist1)

# METHODES IN PYTHON
# list1 = []
# print(help(list.append))

# is we assign any variable while using append method it returns NONE
# list1 = [2,3,4,6]
# list1.append(3.45)
# a = list1.append('hello')
# print(list1)
# print(a)


# You cannot add multiple elements using append method, Just add one argument at the end

# list1 = [2,3,5,6]
# list1.append([32.3,'hello'])
# print(list1)
# print(list1[4][1])

# Extend method
# list1 = []
# help(list1.extend)

# list1 = [2,43,5,3]
# list1.extend([3,'hello'])
# print(list1)


# INSERT METHOD(if you want to add elements in middle
# list1 = []
# help(list1.insert)

# myfamily = ["Khursheed","Naila","Aqsa","Sana","Basirat","Hrm"]

# print("Original family List : " , myfamily)

# myfamily.insert(3,'kiran')
# print("After insert",myfamily)


# POP METHOD (REMOVE The LAST ITEM AND SHRINK AND ALSO RETURN POPED ELEMENT)
# list1 = ['Learing','is','fun','with','kiran','khursheed']
# print("\nBefore pop(): ",list1)
# x = list1.pop()
# print("\nAfter Pop() ",list1)
# print("Element popped is : ",x)

# REMOVE METHOD REMOVE OCCURENCE AND NOT RETURN VALUE BUT UPDATE LIST
# list2 =  ["Khursheed","Naila","Aqsa","Sana","Basirat","Hrm","Naila"]
# print("\nOriginal list: " ,list2)
# x = list2.remove("Naila")

# print(" After remove list2 :",list2)
# print("Return Value of remove:",x)

# CLEAR METHOD 
# list1 = []
# help(list.clear)


# list2 =  ["Khursheed","Naila","Aqsa","Sana","Basirat","Hrm","Naila"]
# print("\nOriginal list: " ,list2)
# x = list2.clear()

# print(" After remove list2 :",list2)
# print("Return Value of clear:",x)

# typecasting in List
# str1 = "Learning is Fun"
# print(type(str1))
# print("\nOriginal string is :" ,str1, "and its type is :",type(str1))
# mylist = list(str1)
# print(mylist)

# SPLIT IN LIST
# str2 = "Data science is GR8 Degree"
# list2 = str2.split()
# print(list2)

# JOIN APPLY ON LIST AND ALSO ON STRING
# list1 = ['This','is','getting','more','and','more','interesting']
# str3 = ' '.join(list1)
# print(str3)
# print(type(str3))
# JOIN STRING
# a = "Data science is the best Field"
# a = '#'.join(a)
# print(a)

# #FUNCTIONS IN LIST
# list_num = [3,4,6,8,5,3]
# print("Length of list :",len(list_num))
# print("max element in list",max(list_num))
# print("min element in list:",min(list_num))
# print("sum of element in list:",sum(list_num))

# Alias in List(Assign Same list[] to a different variable ,both variable point the same object in same memory)

# list1 = [1,2,3,4]
# list2= list1
# print("ID of old list:",id(list1))
# print("ID of new list:",id(list2))

# list2[2] = 9
# print("\n old List:",list1)
# print("new list:",list2)

# Shallow Copy
# list1 = [1,2,3,4]
# list2= list1
# print("ID of old List:",id(list1))
# print("ID of new List:",id(list2))
# list2[2]= 9
# print('\n old List:',list1)
# print('New list:',list2)

# Shallow Copy by using import 

# import copy 
# list1 = [1,2,3,4]
# list2 = copy.copy(list1)
# print("ID of old List:",id(list1))
# print("ID of new List:",id(list2))

# list2[2]= 's'
# print('\n old List:',list1)
# print('New list:',list2)

# Nested list in shallow copy
# import copy
# old_list =[[1,2,3],[4,5,6],[7,8,9]]
# new_list = old_list.copy()

# print("ID OF OLD LIST:",id(old_list))
# print("ID OF NEW LIST:",id(new_list))

# new_list[2][0]= 'a'
# print("OLD LIST",old_list)
# print("NEW LIST:",new_list)

# DEEPCOPY IN LIST
# import copy

# old_list =[[1,2,3],[4,5,6],[7,8,9]]
# new_list = copy.deepcopy(old_list)


# print("ID OF OLD LIST:",id(old_list))
# print("ID OF NEW LIST:",id(new_list))

# new_list[2][0]= 'a'
# print("OLD LIST",id(old_list))
# print("NEW LIST:",id(new_list))
# print("OLD LIST :",old_list)
# print("NEW LIST :",new_list)


# SORTING IN LIST Sort thing in ascending order and descending order
# list_num = [2,4,6,1,7,9,5]
# print("ORiginal list",list_num)
# list_num.sort()
# print("Ascending Sort:",list_num)

# list_num.sort(reverse=True)
# print("Descending order",list_num)

# list_name = ["XYZ","ABC","MNO","KIRAN"]
# print("Original list:",list_name)
# list_name.sort()
# print("Ascending Sort",list_name)
# list_name.sort(reverse=True)
# print("Descending Sort",list_name)

# SORTING ON THE BASE OF LENGTH

# list1 = ['ccc','aaaaa','bb','d']
# list1.sort()
# print(list1)

# list1 = ['ccc','aaaaa','bb','d']
# list1.sort(key=len)
# print(list1)

# Sort list by last word 
# def last(word):
#     return word[-1:]
# print(last("Zainab"))


# list1 = ['abcz', 'xyza','bas',"kiran"]
# list1.sort(key=last)
# print(list1)

# #Using operator on list 
# list_num = [3,4,7,3,26,2]
# print

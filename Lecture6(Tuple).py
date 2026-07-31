# #First Tuple using Paranthesis and tuple is immutable
# t1 = (1,2,3,4,5)

# #You can Also Write without paranthesis
# #t1 = 1,2,3,4,5
# print("Tuple 1 is :",t1)

# t2 = (2.3,5.3,2.8) #Tuple of floats
# print("Tuple 2 is:",t2)

# t3 = ('hello','this','f') # tuple with string 
# print(t3)

#Tuple with float
# t4 = (True,False,True)
# print("t4 tuple is",t4)
# print(type(t4))

# #Empty Tuple

# t5 = ()
# print("t5 tuple is:", t5,type(t5))

# t6 = (25,)
# print("\nt6 tuple is:",t6)
# print(type(t6))

#NESTED TUPLE: A tuple can also have another tuple,or list as an item
# t1 = ("kiran",30,5.5,(10,"khursheed"))
# print(t1)

#List in tuple
# t2 = (1,'hello',[8,'Ok',6],[1,2,"BYE"])
# print('T2 is:',t2) 

#A List within a tuple is still mutable
# t1 = (1,'hello',[8,'ok',6],(1,2,'BYE'),5.5)
# t1[2][1] = 'Not Ok'
# print(t1)
# print(type(t1))
# print(type(t1[2]))

#Like list ,tuple allow duplicate elements
# t1 = (1,'hello',[8,'ok',6],(1,2,'BYE'),'hello','hello')
# print(t1)

#You can access element of tuple using indexing which starts from zero
# t1 = ('Kiran',30,5.5,(10,'Khursheed'))
# print(t1[2])
# print(t1[3])

# # #accessing Nested tuple element
# print(t1[0][2])
# print(t1[3][1][7]) 
# #accessing second element of Nested tuple at index 3
# print(t1[2])

#Negative indexing starts looking at the tuple from the right hand side
# t1 = ('Kiran',30,5.5,(10,'Khursheed'))
# print(t1[-1])
# print(t1[-2])

#index(value) method is used when you know the tuple element and want to get its index 
#index(value) method returns the index of the first matched item with its only argument

# myt =  (27,4.4,"kiran",64,"khursheed",19,'aqsa','kiran')
# print("mytuple :",myt)
# print(" mytuple index",myt.index('kiran'))

#Slicing in tuple
# t1 = ('a','b','c','d','e','f','g','h','i')
# print(t1)
# Slicing by using strides
# print(t1[::])  # A default step of 1
# print(t1[::1])  # A step of 1
# print(t1[::2])  # A step of 2
# print(t1[::3])

 #Reverse slicing
# print(t1[::-1]) # Take 1 step back each time
# print(t1[5:1:-1]) # Take 1 step back each time
# #if start is less than end in case of a negative step, it will return empty string
# print(t1[2:10:-1])
# print(t1[::-2]) # Take 2 steps back

#Concatination use + operator to concatinate two tuples

# food_item1 = ('fruit','bread',"veggies")
# food_item2 = ('meat','spices','burger')
# food  = food_item1 + food_item2
# print(food)

# #Replicating tuples 

# # use tuples * n syntax to create large tuple by repeating the tuple n times
# name = ('kiran''khursheed','Hrm')
# a = name*3
# print(a)

#tuple of 100 k's
# buff = ('k',)
# new_buff = buff * 100
# print(new_buff)

# #using join method in tuple
# t1 = ("this",'is','getting','more','and','more','interesting')
# print(t1)
# t2 = ' '.join(t1)
# print(t2)
# print(type(t2))

# str3 = "#".join(t1)
# print(str3)
# print(type(str3))
# rv1 = "is" in t1
# print(rv1)
# rv2 = "is" not in t1
# print(rv2)


#sorting a dictionary by it values with numeric values

# t1 = (3,4,8,1,7,5)
# print("Original tuple",t1)

# list1 = sorted(t1)
# list2 = sorted(t1,reverse=True)
# print("Ascending order :",list1)
# print("Descending order", list2)

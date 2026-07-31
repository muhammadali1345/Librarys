# # First set 
#Sets are unindex and unordered and also mutable

# s1 = {1,2,3,4,5}
# print((s1,type(s1)))

# #You can create a set by this method
# s1 = set([1,2,3,4,5])
# print(type(s1))

# s2 = {3,4,5.4,5.2,8.3}
# print(s2,type(s2))
#using float
# s2 = set([2.2,23.2])
# print(s2)
# print(type(s2))

# #using string
# s3 = {"Hello","This","is"}
# s3 = set(['hello'])
# print(s3)


#Heterogenous
# s1 = {'kiran',384,2.3}
# print(s1,type(s1))


# s2 = set(['learning','is','fun','with','kiran','kiran'])
# print(s2)

# a = {2,3,5}
# b = {5,3,2}
# print(id(a),id(b),)
# print("Both are equal?:",a == b)
# print("Both are same or not:" ,a is b)

#You cannot change the element by indexing

#You cannot have a list,set or dictionary inside a set ,it gives an error
# s1 = {'KIRAN',9,[43,'KIRAN']}
# print(s1)

#Nested set: sets can have another tuple as an item

# s1 = {'kiran',4,3,(10,'Hrm')}
# print(s1)

# #Nested set are not allowed because they are not hash values
# s1 = {'kiran',9,{'kiran'}}
# print(s1)

# myset = set(['learning ',3,34.3])
# for i in myset:
#     print(i)

# # Create and empty set 
# set1 = set()
# set1.add(25)
# set1.add(74)
# print(set1)

# #Adding an exisiting element
# set1.add(25)
# print(set1)

# #Adding a tuple 
# set1.add((19,25))
# print("set after adding three element",set1)

#Update() method is used to add one two or more element
# set3 = set(['kiran',22])
# set3.update(['Khursheed', 23,65])
# print(set3)

# #You cannot add a single numeric value being not iterable
# set3 = set([3,4,12])
# set3.update([45])
# print(set3)

# #You cannot add string 
# set3 = set([3,4,12])
# set3.update(['kiran'])
# print(set3)

#The update() ,method also accept a list having one or more tuples as its argument
# set4 = set([4,5,67])
# set4.update(2,3),(5,4) #Not valid try again
# print(set4)

# #SET.POP()
# set1 = {'learning','is','fun','with','kiran'}
# print("Original set :",set1)

# x = set1.pop()
# print("POPED ELEMENT OF SET :",x)
# print(set1)


# #SET.REMOVE()
# set1 = {'learning','is','fun','with','kiran'}
# print("Original",set1)

# x = set1.remove('kiran')

# print("RETURN VALUE",x)
# print("Set",set1)

#Discard method

# s2 = set({'Welcome','to','course','of','Advance','Python','with','kiran'})
# y = s2.discard('kiran')
# print(s2)

# #Clear Method
# s2.clear()
# print(s2)


# #DEL Keyword
# s1 = set({'Welcome','to','course','of','Advance','Python','with','kiran',3,2,6,8})
# # del s2
# # print(s2)
# print("length of set",len(s1))
# print("min element in set",min(s1))

# Unions of set (Merge both the sets)
# set1 = {'kiran','khursheed'}
# set2 = {'aariaz','shifa','abdul ahad'}
# set3 = set1 | set2
# set3 = set2.union(set1)
# print(set1)
# print(set2)
# print(set3)

#Intersection in sets (Select the same element in both list)
# set1 = {'kiran','khursheed'}
# set2 = {'aariaz','shifa','abdul ahad','kiran'}
# set3 = set1 & set2 
# set4 = set1.intersection(set2)
# print("Set1",set1)
# print('set2',set2)
# print('set3',set3)
# print('set4',set4)

#Difference of set in set (Select the unique element in set and remove the same element)

# set1 = {'kiran','khursheed','abdul ahad','shifa'}
# set2 = {'aariaz','shifa','abdul ahad'}
# set3 = set1 - set2
# set4 = set1.difference(set2)
# print("Set1",set1)
# print('set2',set2)
# print('set3',set3)
# print('set4',set4)

#The symmetric difference of two sets is a set containing all elements that belong to either of the sets, but not to both.

# set1 = {'kiran','khursheed','abdul ahad','shifa'}
# set2 = {'aariaz','shifa','abdul ahad'}
# # set3 = set1 ^ set2
# set4 = set1.symmetric_difference(set2)
# print("Set1",set1)
# print('set2',set2)
# # print('set3',set3)
# print('set4',set4)

# #Checking subset
# #issubset (issubset() checks whether all elements of one set are present in another set.)
# set1 = {1,2,3,4,5,6,7}
# set2 = {1,2,3,4}
# print(set1.issubset(set2))
# print(set1<=set2)

# #ISSUPERSET(issuperset() checks whether a set contains all the elements of another set.)
# print(set1.issuperset(set2))
# print(set1>=set2)

# #ISDISJOINT (isdisjoint() checks whether two sets have no common elements)
# print(set1.isdisjoint(set2))
# print(set1<=set2)





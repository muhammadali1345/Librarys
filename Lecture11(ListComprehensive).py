# oldlist = [5, 3, 6, 2]
# newlist = []


# for i in oldlist:
#     newlist.append(i*i)

# print(newlist)


# oldlist = [5, 3, 6, 2]

# newlist = [i*i for i in oldlist]

# print(newlist)


# list1 = [1, 9, 12, 88, 65, 7, 20, 55, 47, 32]
# newlist = []

# for i in list1:
#     if (i%2 == 0):
#         newlist.append(i)
# print(newlist)

#Example
# list1 = [1, 9, 12, 88, 65, 7, 20, 55, 47, 32]

# newlist = [i for i in list1 if (i % 2 == 0)]

# print(newlist)

#Example 
# #1-100 range -----> 3 and 5 both divisible
# numbers = [i for i in range(1,101) if i%3==0 and i%5==0]
# print(numbers)

#Remove Vowels in List comprehensive

# name = 'beautiful name'
# new_list = [i for i in name if i not in 'aeiou']
# new_name = ''.join(new_list)
# print(new_name)

#Replace number with zero
# numbers = [10,-2,5,-7,5]

# new_list = [i if i>0 else 0 for i in numbers]

# print(new_list)

fruits = ['apple','banana','cherry','kiwi']
#First Method
# new_list = []
# for i in fruits:
#     if i[::-1]==i:
#         new_list.append(i)
# print(new_list)

#Second Method
# new_list1 = [i[::-1] for i in fruits]
# print(new_list1)

#Palindrom with list comprehensive
# name1 = ['madam','noon','bob','level''Python','Ali']
# new_list2 = [[i for i in name1 if i == i[::-1]]]
# print(new_list2)


#Dictionary comprehensive
#Exaple 1 
# list1 = [1,2,3,4,5]
# dict1 = {key:key*3 for key in list1}
# print(dict1)

#Example 2
# #Suppose we have a list containing numbers from 1 to 10. We want to create a dictionary having dictionary keys as the values of that list and dictionary values as cubes of the values in the list. However, the dictionary should contain only those key:value pairs, where the dictionary values are divisible by 4
# list1 = range(11)
# dict1 = {key:key**3 for key in list1 if key**3%4 ==0}
# print(list(list1))
# print(dict1)

#Example 3 
# dict1 = {'milk':120.0,'chocolate':45.0,'bread':80.0}
# increase = 1.25
# dict2 = {key: value*increase for (key, value) in dict1.items()}

# print(dict2)


#Converts Roman in Numbers 
values = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000
}
total = 0
prev = 0
roman = input("Enter a roman Number").upper()
for i in roman[::-1]:
    if values[i]<prev:
        total -= values[i]
    else:
        total +=values[i]
        prev = values[i]
print(total)
# dict = {"Name":"Ali",
#         "City":"Lahore",
#         "Student":"BSCS"
#         }
# print(dict["Name"])
# print(dict["City"])
# print(dict["Student"])

# Touple in Dictionary
# dict2 = dict({("name","ali"),("Agr ", 22)})
# # print(dict2)

# B. #Duplicate values are allowed but DOESN't allow Duplicate Keys
# d1 = {"name1":"kakamana",
#       "name2" : "kakamana"}
# #This will not raise an error,but will overwrite the corresponding to 
# d1 = {"name1":"kakamana",
#       "name1" : "kiran"}
# print(d1)

# C. Key inside dictionary must be of immutable data types
# tuple is immutable
# d1 = {"kakamana":"name",
#       (23,12,54):"marks"}
# print(d1)

# # #List is mutable it gives an error
# d1 = {"kakamana":"name",
#       [23,12,54]:"marks"}
# print(d1)

# D. Values inside Dictionary can be of mutable/immutable data types

# d2 = {"name":(21,"Ali"),
#       "City":["Lahore"]}
# print(d2)

# E. Dictionary are hetrogenios
# dict3 = {"name":"ALi",
#          1:10,
#         }
# print(dict3)

# F. Dictionary can be nested to arbitary depth


# Creating nested Dictionary

# dict3 = {'name':'Ali',
#          'occupation':'Consultant',
#          'Address':{'house':3,'area':"Cantt",
#                     'city':"Lahore"},
#                     'Phone': "03001005515"}
# # print(dict3)
# #Access Items
# print(dict3["Address"])
# print(dict3.keys())

# Access item
# dict3 = {"name":"Kiran",
#          "occupation":"Consultant",
#          "Address":{"house":3,"area":"xyz",
#                     "City":"Lahore"},
#                     "phone":"0300-0000000"}
# #Square value give you error if value not found
# print(dict3["Address"])
# #get will not give you any error if value not found
# print(dict3.get("Address"))

# #To retrive value from nested dictionary

# print(dict3["occupation"][3])
# print(dict3["name"][2])
# print(dict3["Address"]["City"].upper())

# #using get to find index
# print(dict3.get("occupation").index("s"))
# print(dict3.get("name").index("a"))
# print(dict3.get("Address").get("City").index("h"))

# C.Retrieving all key:value pairs from Dictionary using dict.items()

# d1 = {'name':'Ali',
#       'age':22,
#       'address':'Johar Town',
#       'marks':[60,40,30]}
# print(d1.items())
#Retrieving all key pairs from Dictionary using dict.keys()
# print(d1.keys())
# print(d1.values())
#Address update 
# d1["address"] = "model town"
# print(d1)

# Adding a new key:value pair
# d1 = {'name':'Ali',
#       'age':22,
#       'address':'Johar Town',
      # 'marks':[60,40,30]}
# d1['key1'] = 'value1'
# print(d1)

# #dict.Update method
# d1.update({'name':'Kiran khursheed'})
# print(d1)

# d1.update({'key2':'value2'})
# print(d1)

# Remove key:value from the list using del
# d1 = {'name':'Ali',
#       'age':22,
#       'address':'Johar Town',
#       'marks':[60,40,30]}
# del d1['age']
# print(d1)
#will generate an error
# del d1
# print(d1)

# Removing Element using d1.popitem() Method
# d1 = {'name':'Ali',
#       'age':22,
#       'address':'Johar Town',
#       'marks':[60,40,30]}
# print(d1.popitem())
# print(d1)

# Removing Elemens using pop()
# d1 = {'name':'Ali',
#       'age':22,
#       'address':'Johar Town',
#       'marks':[60,40,30]}
# print(d1.pop('name'))
# print(d1)
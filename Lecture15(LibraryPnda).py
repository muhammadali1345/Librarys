# import pandas as pd

# x = {'Name':['Rose','john','Jane','Mary'],
#      'ID':[1,2,3,4],
#      'Department':['Architect group','Software Engineer','Labour','Teacher'],
#      'Salary':[100000,80000,90000,90500]
#      }

# x = pd.DataFrame(x)
# print(x)

#SERIES IS ONE DIMENTIONAL
# import pandas as pd

# list1 = ['Kiran', 'Khursheed', 'Aqsa', '','Sana']  # note the empty string

# # When index is not provided, it creates an index for the data starting from zero and with a step size of one.
# s = pd.Series(Data=list1)
# print(s)
# print(type(s))

# import pandas as pd

# result = {'Student':['David','Samuel','Terry','Evans'],
#           'Age':[27,24,32,22],
#           'Country':['UK','Canada','China','USA'],
#           'Course':['Pyhton','Data Structures','Machine Learner','Web Development'],
#           'Marks':[85,72,89,76]
#           }
# df1 = pd.DataFrame(result)
# print(df1)
# print(df1[['Marks']])

# print(type(df1[['Marks']]))
# print(type(df1['Marks']))
# print(type([df1['Marks']]))


# # LOC in Pandas
# import pandas as pd

# x = {
#     'id': [101, 102, 103, 104, 105, 106, 107],
#     'name': ['Ali', 'Akbar', 'Ahmed', 'Sara', 'Ayesha', 'Usman', 'Fatima'],
#     'department': ['IT', 'HR', 'Finance', 'Marketing', 'Sales', 'IT', 'Accounts'],
#     'salary': [50000, 60000, 55000, 65000, 58000, 70000, 62000]
# }

# df = pd.DataFrame(x)
# df1 = df.iloc[0,2]
# # df = df.set_index('id')
# df2 = df.loc[1,'salary']


# print(df)
# print(df1)
# print(df2)

# df3 = df.iloc[0:3 ,0:4]
# print(df3)

# df4 = df.loc[0:4,'id':'name']
# print(df4)
# df5 = df[df['salary']>62000]
# print(df5)

# # #reading csv files from the direct link of Dataset 
import pandas as pd
filename = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%204/data/TopSellingAlbums.csv"
df = pd.read_csv(filename)
print(df)
print(df['Length'])

#LAB
# import pandas as pd
# filename = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%204/data/TopSellingAlbums.csv"
# df = pd.read_csv(filename)
# # print(df)

# df_class = df.loc[df['Released'] == 1977]
# print(df_class)

# df_class.to_csv('ttt.csv')
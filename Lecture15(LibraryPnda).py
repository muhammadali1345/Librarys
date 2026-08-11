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
# s = pd.Series(list1)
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
# # df1 = df.iloc[0,2]
# # # df = df.set_index('id')
# # df2 = df.loc[1,'salary']


# print(df)
# # print(df1)
# # print(df2)

# df3 = df.iloc[0:3,0:4]
# print(df3)

# df4 = df.loc[0:4,'id':'name']
# print(df4)
# df5 = df[df['salary']>62000]
# print(df5)

# # #reading csv files from the direct link of Dataset 
# import pandas as pd
# filename = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%204/data/TopSellingAlbums.csv"
# df = pd.read_csv(filename)
# print(df)
# print(df['Length'])

# #LAB
# import pandas as pd
# filename = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%204/data/TopSellingAlbums.csv"
# df = pd.read_csv(filename)
# # print(df)

# df_class = df.loc[df['Released'] == 1977]
# print(df_class)

# df_class.to_csv('ttt.csv')

# import pandas as pd

# data = {
#     "Date": [
#         "2026-08-01","2026-08-01","2026-08-01","2026-08-01","2026-08-01",
#         "2026-08-02","2026-08-02","2026-08-02","2026-08-02","2026-08-02",
#         "2026-08-03","2026-08-03","2026-08-03","2026-08-03","2026-08-03",
#         "2026-08-04","2026-08-04","2026-08-04","2026-08-04","2026-08-04",
#         "2026-08-05","2026-08-05","2026-08-05","2026-08-05","2026-08-05"
#     ],
#     "City": [
#         "Lahore","Karachi","Islamabad","Peshawar","Quetta",
#         "Lahore","Karachi","Islamabad","Peshawar","Quetta",
#         "Lahore","Karachi","Islamabad","Peshawar","Quetta",
#         "Lahore","Karachi","Islamabad","Peshawar","Quetta",
#         "Lahore","Karachi","Islamabad","Peshawar","Quetta"
#     ],
#     "Temperature": [
#         37,33,35,39,31,
#         38,32,34,40,30,
#         36,31,33,38,29,
#         37,32,34,39,30,
#         38,33,35,40,31
#     ]
# }

# df = pd.DataFrame(data)
# print(df)

# # Save to CSV
# df.to_csv("weather_dataset.csv", index=False)


# import pandas as pd
# df = pd.read_csv('weather_dataset.csv')
# # print(df)

# lhr = df.groupby('City').get_group('Lahore').min()
# kci = df.groupby('City').get_group('Karachi').min()
# qta = df.groupby('City').get_group('Quetta').min()
# s1 = pd.Series(data=[lhr,kci,qta],index=['l.min','k.min','q.min'])
# s1.name = 'Min Temperature'
# s1.to_csv('min_temp.csv',index=True)
# print(s1)


# import pandas as pd

# df = pd.read_csv(r'D:\data Class\Python LAbs\servey.csv')
# # print(df)
# print(df.columns)

#Pandas Concatenation

# import pandas as pd
# Pak_Weather = pd.DataFrame({
#     'Date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04'],
#     'City': ['Karachi', 'Lahore', 'Islamabad', 'Murree'],
#     'Temperature': [35, 30, 25, 20],

# })
# print(Pak_Weather)

# UAE_Weather = pd.DataFrame({
#     'Date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04'],
#     'City': ['Dubai', 'Abu Dhabi', 'Sharjah', 'Ajman'],
#     'Temperature': [40, 38, 37, 36],
#     'Humidity': [20, 25, 30, 35]
# })
# print(UAE_Weather)

# #Row Concatenation
# a = pd.concat([Pak_Weather, UAE_Weather], axis=0)
# print(a)
# # Coloumn Concatenation
# # b = pd.concat([Pak_Weather, UAE_Weather], axis=1)
# # print(b)

# df1 = pd.DataFrame(UAE_Weather)
# print(df1.pivot(index = 'Date', columns = 'City'))

import pandas as pd
df = {
    'gender':['male','female','female','female'],
    'sport':['cricket','cricket','football','baseball'],
    'age':[34,23,24,25,],
    'height':[72,72,73,74,],
    'weight':[200,130,150,120]
}
df1 = pd.DataFrame(df)
print(df1)
df1.to_csv('Family.csv')

print(df1.pivot_table(index = 'gender',columns = 'sport'))
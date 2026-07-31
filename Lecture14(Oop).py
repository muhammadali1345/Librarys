# class Car:
#     def __init__(self,brand,color):
#         #instance attributes
#         self.brand = brand 
#         self.color = color
#         #class attributes
#         self.engine = "xxx"

# #Creating object (Instance)
# my_car = Car("tesla","Red")
# print(my_car.brand,my_car.color) #Output tesla
# print(my_car.engine)



# class student:
#     #init is a constructor
#     def __init__(self,name,rollno,email):
#         #instance attributes
#         self.name = name
#         self.rollno = rollno
#         self.email = email
#         #class attributes 
#         self.age = 25
# my_stu = student("Muhammad Ali",23,"malira8528@gmail.com")
# print(my_stu.name,"  ",my_stu.rollno,"  ",my_stu.email," ",my_stu.age)
# my_stu1 = student("Anas Ali",24,"anasraza976@gmail.com")
# print(my_stu1.name," ",my_stu1.rollno,"  ",my_stu1.email," ",my_stu1.age)

#Methode in classes
# class circle:
#     def __init__(self,radius):
#         self.radius = radius

#     def area(self):
#         return 3.14 * self.radius**2
#     #if it gives you memory in the result just use this function to print actual value 
#     def __str__(self):
#         return f"{self.radius} is the radius of my circle"
# c = circle(3)
# print(c)

#Create a bank class in which you can deposit and withdraw money
class Bank:
    def __init__(self,dep,withdraw,amount):
        self.dep = dep
        self.withdraw = withdraw
        self.amount = amount

bnk = Bank(200,100,2000)
print("DepositAmount :",bnk.dep,"  ","withdraw amount :",bnk.withdraw,"   ","Total amount :",bnk.amount)
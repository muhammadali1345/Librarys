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
# class Bank:
#     def __init__(self,dep,withdraw,amount):
#         self.dep = dep
#         self.withdraw = withdraw
#         self.amount = amount

# bnk = Bank(200,100,2000)
# print("DepositAmount :",bnk.dep,"  ","withdraw amount :",bnk.withdraw,"   ","Total amount :",bnk.amount)

#Inheritance in python
# class Animal:
#     def speak(self):
#         print("Animal Speaking")

# class Dog(Animal):
#     def bark(self):
#         print("Woof! Woof!")

# my_dog = Dog()
# my_dog.speak()  # Comes from Animal!
# my_dog.bark()   # Comes from Dog!

# class Employee:
#     def __init__(self, name, salary):
        # self.name = name
#         self.salary = salary
#     def show_salary(self):
#         print(f"My salary is {self.salary}.")
# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         super().__init__(name, salary)  # Inherit name and salary from Employee
#         self.department = department

#     def manage(self):
#         print(f"I manage the {self.department} department.")

# manager1 = Manager("Kiran", 500, "DA")

# # Use the methods
# manager1.show_salary()   # From Employee
# manager1.manage()        # From Manager


#THIS CODE IS NOT WORKING PROPERLY DO IT LATER
# class employee:
#     def __init__(self, salary):
#         self.salary = salary

# class manager(employee):
#     def __init__(self):
#         super().__init__(200000)
#         print("This is manager salary :",calculate_salary)

# class developer(employee):
#     def __init__(self):
#         super().__init__(100000)
#         print("This is developer salary :",self.salary)

# my_emp = manager()
# my_emp1 = developer()
# print(my_emp.calculate_salary(my_emp))
# print(my_emp1.calculate_salary(my_emp1))

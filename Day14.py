# Constructors 

# The special type of method that executes automatically when an object is created
# We have only one constructor, _init_
# Constructor is used to define object attributes



# class Students:
#     def __init__(self,name,age,gender):   
#         self.name = name
#         self.age = age
#         self.gender = gender 
        
#     def display(self):
#         print(f"Name ={self.name}")
#         print(f"Age ={self.age}")
#         print(f"fGender ={self.gender}")

# std1 = Students("Prajita Rokaya",26,"Female")
# std1.display()
# print()
# std2 = Students("Riwaj Karki",27,"Male")
# std2.display()
# print()
# std3 = Students("Jit Rokaya",30,"Male")
# std3.display()
# print()



# Decorator 
# Decorator is a function tha receives another function as argument 
# Decorator modifies the received function without changing its original code 
# Decorator has the nested wrapper function that modifies the received function
# Decorator return the wrapper function 
# We use decorator by@ as prefix to the director_name just above the function


# def my_decorator(func):
#     def wrapper():
#         for i in range(5):
#             func()
#     return wrapper 

# @my_decorator
# def abc():
#     print("Prajita Rokaya")
    
# abc()

# @staticmethod
# @abstractmethod

# Inheritance 
# The child class inherits the properties from parent class 

# Types:
# 1. Single Inheritance
#  One child class inherits from only one parent class 

# 2. Multiple Inheritance
# One child class inherits from multiple parent class 

# 3. Multiple Level Inheritance 
# First parent class inherits from Grandparent class 
# If child inherits from parent class,
# Child class can access the properties of grandparents also 

# Note: The object first searches from properties in their own class

# class Parent:
#     name = "Parent"
    
#     def display(self):
#         print("I am displaying from Parent class")
#         # If one child inherits from single parent then it is single inheritance
# class Child:
#     name = "Child"
    
#     def display(self):
#             print("I am displaying from Child class")
            
# c1 = Child()
# print(c1.name)
# c1.display()

# Eg: Multiple Inheritance

# class Parent1:
#     name = "Parent 1"
    
#     @staticmethod
#     def display():
#         print("I am displaying from Parent 1")

# class Parent2:
#     name = "Parent 2"
    
#     @staticmethod
#     def display():
#         print("I am displaying from Parent 2")       
    
    
# MRO 
# Method Resolution Order
# It is an order that defineswhich class to visit next
# It is always generated from the class, not object

# sUPER METHOD  
# Multilevel inheritance 

# Ecommerce system using file handling 
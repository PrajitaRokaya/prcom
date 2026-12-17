# OOP => Object Oriented Programming 
# In OOP, we create classes and objects 

# In class, the structure of object is defined 
# Object is simply a instance of a class 

# attributes => the variables defined inside the class 
# methods => the functions defined inside the class 

# class keyword is used to define a class
# Syntax to define a class 
# class class_name:
#     attributes
#     methods

# class Students:
#     name = "Prajita Rokaya"
#     age = 25
#     gender = "Female"
    
#     def read(self):   # jun object bata method call vako cha tei object lincha
#         print("I am reading book")
#         print(self)
        
# By only defining a class doesnot works, we need to create an object from class 
# To create an object, we need to call the class 

# std1 = Students()   # student object
# print(std1)           # print of std1
# print(std1.name)
# print(std1.age)
# print(std1.gender)
# std1.read()    # object pass in method 
# print()
# std3 = Students()
# print(std3)
# std3.read()
# print(std3.name)
# print(std3.age)
# print(std3.gender)

# This data called class Attributes 
# The value of the attributes donot change according to the object 
# To create object attributes, we always need a method 

class Students:
    Inst_name = "Mindrisers"  # If we have to build class attrubutes we define inside class
    def set_info(self, name, age, gender):
        # To define an object attribute, we should always 
        self.name = name
        self.age = age
        self.gender = gender
    def display(self):
        print(self.name) 
        print(self.age)
        print(self.gender)
        print(self.Inst_name)
std1 = Students()
std1.set_info("Prajita Rokaya",25,"Female")
std1.display()
print()
std2 = Students()
std2.set_info("Riwaj Karki",27,"Male")
std2.display()
print()
std3 = Students()
std3.set_info("Jit Rokaya",30,"Male")
std3.display()

# What are the four characteristics of OOP
# Inheritance
# Encapsulation
# Polymorphism
# Abstraction
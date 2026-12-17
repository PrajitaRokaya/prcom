#Basic Data types 
# 1. Ineger (int) => Whole numbers, Negative numbers
# 2. Float(float) => Decimal numbers 
# 3. String (str) => Alphanumeric, symbols characters, Wrapped with "" or """" ''
# 4. Boolean(bool) => Either True or False

# name = False
# print(type(name))

num1 = input("Enter number 1: ")
num1 = int(num1)
num2 = input("Enter number 2: ")
num2 = int(num2)
print(type(num1))
print(type(num2))
result = num1+num2
print(result)


# int()
# float()
# num()
# bool()

# Operators in Python 
# The symbols that performs specific operation on the operands 
# 1. Arithmetic operators => + - * / % ** //
print(2+5)
print(2-5)
print(2*5)
print(5/2)
print(5%2)
print(5**2)
print(5//2)

# Assignment Operators => =, +=, -=, *=, /=, %=

a = 5
print(a)
a += 2
print(a)
a *= 2
print(a)
a /= 2
print(a)


# Comparison Operators <> <= >= == !=
# Comparison Operators always gives result in Boolean 
print (5)
print(5>5)
print(5<=5)
print(5>=5)
print(5==5)
print(5!=5)

# Logical operators  and or not
 
 
# Membership operators in not in 
# Works in group data types 
# list1 = [1,2,3,4,5]
# print(5 not in list1)
# print('5' not in list1)
# consisting of elements or multiple elements 


# Identity operators 
# Works similar to ==, !=
# ==, != compares  the value, is isnot checks the memory location 
a = [1,2,3,4,5]
b = [1,2,3,4,5]
c = a
print(a is b)
print(a == b)
print(a is c)
print(a == c)

# every new varibles assign new location 
# c doesn't assign new location because c is pointing to a 

# Task for today
# Types of Data Types 

# 1. Mutable Data Types 
# The data types that can be modified after creation.
# Mutable data types are lists, dictonaries and sets.

# 2. Immutable Data Types 
#The data types that cannot be modified once created. 
# Immuatble data types are integer, floats, strings and tuples.
# It can be modified, by creating a new object 

items = [1, 2]
items.append(3)       
# Changes the existing list

name = "Pra"
name = name + " Zee"  
# Creates a new string; the original string isn't changed

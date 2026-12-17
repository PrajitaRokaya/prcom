# Local Variables and Global Variables
# Local variables are the variables defined inside the function.
# Those variable can be accessed from inside the function only.
# name = "Ujjwal"
# def sum(a,b):
#     print(a+b)
#     print(name)
# sum(5,10)
# print(a)
# print(name)

# GLobal Variables can be accessed from anywhere, defined outside the function


# Types of Functions

# 1. Lambda FUnctions
# FUnction in one line
# It is also called nameless function because we dont need name to define lambda function
# during the function call, we need function
# syntax:
# lambda parameters : operation
# lambda automatically returns the operation value
# lambda is used only for smaller functions

# sum = lambda a,b:print(a+b)
# sum(5,10)
# print(sum(10,20))


# Map
# Map applies a function to every element of group data type
# map takes two arguments: a function and a group data type
list1 = [1,2,3,4,5]
# result = map(lambda x:x**2, list1)
# print(list(result))

# list2 = []
# for i in list1:
#     list2.append(i**2)
# print(list2)

# filter
# filters the value from group data type, function that has condition
# filter(function, group data type)
# result = filter(lambda x: x>3,list1)
# print(list(result))


# reduce 
# reduce reduces the elements of group data type into a single value, according to our function
# reduce(function, group data type)
# from functools import reduce
# result = reduce(lambda x,y:x+y, list1)
# print(result)


# zip
# Zip requires multiple lists(group data type) of homogeneous type
# list1 = ["Ujjwal","Ram","Sita","Hari"]
# list2 = ["Maths","Science","English"]
# list3 = [99,98,97, 98]

# result = zip(list1,list2,list3)
# print(list(result))
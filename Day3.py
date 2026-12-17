# String => Anything wrapped with '' or "" or """ """, ''' ''' 

# Group Data Type
# The data type that consists of multiple elements

# 1. List 
# Wrapped with []
# List contains multiple elements of any dat type, even another list 
# List is an ordered mutable data type
# eg:
a = [1,2,3,2.5,3.4,"Prajita","Rokaya",[1,2.5,"Hello"],(1,2,3), {1,2,3},{"age":27.5}]
print(a)
# Nested list => List inside list
# list()


# Tuple 
# It is used for constants 
# It ia an ordered group data type wrapped with ()
# Tupple is immutable data type 
# Nested tuple => Tuple inside tuple 
# Eg: 
tuple1 = (1,2,3, "Prazee",[1,2,3],(1,2,3))
print(tuple1) 

# 3. Set
# Set are unordered data type wrapped with {}
# It has not fixed order 
# Set cannot contains duplicate data types
# Set cannot contains group data type as its element except string
# Eg:
set1= {"PRA", 1,2,3,4,5,"Prajita", "Rokaya"}
print(set1)

# 4. Dictionary 
# Wrapped ordered with {}
# Elements are written in key:value pair
# keys are mostly string, (immutable data type)
# values can be of any data type

dict1 ={
    "name": "Prajita Rokaya",
    "age": 26,
    "Position":"Data Scientist",
    "list": [1,2,3],
    "tuple":(1,2,3),
    "set":(1,2,3),
    "dict":{
        "a":5
    }
}  
print(dict1)


# List indexing and slicing 
# Indexing: Accessing a element of a particular index 
list1 = [1,2,3,4,5]
list1.append("Prajita")
print(list1)

name = "Prajita Rokaya"
print(name)
name1 = name.lower()
print(name1)

# List Indexing and Slicing
# Indexing: Accessing a element of a particular index 
list1 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98,99]
print(list1)


# Slicing : Extracting the subset from list 
# Slicing the elements of list 
# imp step in python 

print()
print()
print(list1[21:0:-3]) # Positive Slicing => step positive

print()
print()
print(list1[::-1])

# Task 20 question of indexing and slicing 
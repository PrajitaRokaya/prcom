# Match case => Similar to Switch case of C 
# First we match the variable with multiple class
# The match case only executes
# If default case is provided,
# Default case is executed when none of the cases matches


choice = input("Enter 1 for addition,  2 for substraction, 3 for multiplication, 4 for division: ")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
match choice:
    case '1':
        print ("Addition = ", a+b)
    case '2':
        print ("Substraction = ", a-b)
    case '3': 
        print ("Multiplication = ", a*b)
    case '4': 
        if b == 0:
            print ("B cannot be 0")
        else:
            print ("Division = ", a/b)
    case _:
        print("Invalid Input")
        
# input gives result in string
# case checking on interger, choice is in string

# loop
# Loop is used to execute a certain block of code multiple times 

# There are 2 types of loop in Python:
# 1. for loop => used when we know the stopping condition, fix iteration 

# syntax:
# for iterator in iterable:
    # code to be executed

# iterator => A variable that stores the current value while loop is running 
# iterable => A group data type where loop executes
# iteration => One complete cycle of loop 

list1 = [1,5,9,10,15]
for i in list1:
    print (i)    
# i value increases by 1 index 

list1 = {
    "name": "Prajita",
    "age": 26
}
for i in list1:
    print (i)  
    
# In for loop, we use range()
# range(start_value, end_value, step) => Generates sequence of numbers
# for i in range(10): One value means it is for end_value, start will be 0
#   # End value is always exclusive
#      print(i)

# for i in range(2,15): # 3 value means start value, end value ,step
#     # generates the sequence of numbers by stepping out the step
#     print(i)
# print()
# for i in range(2,15,2): # 3 value means start value, end value ,step
#     # generates the sequence of numbers by stepping out the step
#     print(i)

# break and continue 
# When break encounters, it exixts from the current loop 
# continue: when continue encounters, it skips the current iteration, but continues the list 

for i in range (5):
    if i == 3:
        break
    print(i)

# 2 . while loop => when we don't know the stooping condition 
# syntax:
# while condition:
    #code to be executed 
# You may fall into infinite loop in while loop 
a = 10
while a > 0:
    print(a)
    a -= 1  # stopping condition # check stooping condition met or not before evexecuting or running the program 


# Execute the calculator program five times

# Login Register Program 
# Register:
# Ask username and password
# Store the username and password in list 


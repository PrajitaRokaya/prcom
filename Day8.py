# Functions 
# Function is a block of code, that performs specific task 

# To define a function, we use def keyword 
# def function_name(parameters(optional)):
   # Code to be executed
   
# By only defining a function deosnot works, we need to call the function
# To call a function:
# function_name(arguments(optional))

# Parameters => The variables that receives the arguments  # used to define 
# Arguments => Value passed to the function  # if called used to pass 

# Simple example of function
# def abc():
#   print("ABC")
    
# abc()

def sum(a=10,b=10):  # deafult value a=5, b=10
    print(a-b)
    
sum(25,20)
# giving default value for parameters


# Types of arguments 
# 1. Position Arguments=> The parameters receives the arguments based on their position 
# 2. Keyword Arguments => We pass the arguments in key=value pair, where key = parameter.add()
# In keyword arguments, despite its position, the parameters receives the value assigned 

#def sum(a,b):  
#    print(a-b)
    
#sum(b=20,a=25)   # doesnot matter position 

# Types of functions 

# 1. Builtin Functions
# The functions that are pre defined in Python 
# eg: print(), input(), append(), update(), etc

# 2. User defined functions 
# The functions that defined by a programmer 
# eg: sum(), abc(), etc 

# Non Returnable functions
# The functions that do not return any value 
# return keyword is not used 

# Returnable Function
# The functions that return some values 
# return keyword is used 

def sum(a,b):
    return a+b          # any data type mostly varibale or string 
result = sum(5,10)    # call
print(result)
# Return keyword returns the value from where it is being called 

# Args = Arguments. Represented by *
# Kwargs = Keyword Arguments. Represented by **

def func(*args, **kwargs):
    print("Args = ", args)
    print("Kwargs = ", kwargs)

func(1,2,3,4,5, "Prajita", "Rokaya", a=10, b=20, c=27, d="ABC")  
# If you have to pass position arguments or keyword arguments to the same function, position arguments cannot appear after keyword arguments 

# Args all position arguments receive in the form of tuple 
# Kwargs all keyword arguments in the form of dictionary 
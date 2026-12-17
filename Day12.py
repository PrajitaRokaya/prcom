# Exception Handling
# Error Handling 

# try 
# It contains code that may arise an error 
# If error came in try block, except block executes 
# else, try block executes 

# except 
# If error came in try block, this block executes 

# finally - finally donot handel error 
# this block runs anyways 

# try can never be alone 
# either except or finally should pair with try

# num1 = int(input("Enter num1: "))
# num2 = int(input("Enter num2: "))
# print(num1/num2)

# General Error Handling
# try:
#     num1 = int(input("Enter num1: "))
#     num2 = int(input("Enter num2: "))
#     print(num1/num2)
#     list1 = [i for i in range(1,6)]
#     print(list1[10])
# except:
#     print("Error occured")

# list comprehension => simply writing keywords inside list 

# list1 = [ "even" if i%2 == 0 else "odd"  for i in range(1,101)]
# # list comprehension to create our data 
# print(list1)

# Specific error handling 
# Each error is handled differently

# try:
#     num1 = int(input("Enter num1: "))
#     num2 = int(input("Enter num2: "))
#     print(num1/num2)
#     list1 = [i for i in range(1,6)]
#     print(list1[2])
#     file = open("aaa.txt.","r")
#     content = file.read()
#     file.close()
# # except error_name:
# # code to be executed 
# except ValueError:
#     print("The data type(value) mismatched")
# except ZeroDivisionError:
#     print("Num2 cannot be 0")
# except IndexError:
#     print("Cannot find the specified index")
# except:
#     print("An error occured")

# Specific error handling with built-in message 
# try:
#     num1 = int(input("Enter num1: "))
#     num2 = int(input("Enter num2: "))
#     print(num1/num2)
#     list1 = [i for i in range(1,6)]
#     print(list1[10])
#     file = open("aaa.txt.","r")
#     content = file.read()
#     file.close()
# # # except error_name:
# # # code to be executed 
# except ValueError as ve:
#     print(f"An error occured: {ve}")
# except ZeroDivisionError as ze:
#     print(f"An error occured: {ze}")
# except IndexError as ie:
#     print(f"An error occured: {ie}")
# except:
#     print("An error occured")

# Recommended way:
try:
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))
    print(num1/num2)
    list1 = [i for i in range(1,6)]
    print(list1[2])
    file = open("aaa.txt.","r")
    content = file.read()
    file.close()
# except error_name:
# code to be executed 
except FileNotFoundError:
    file = open("aaa.txt","w")
    file.close()
except Exception as e:
    print("An error occured: {e}")
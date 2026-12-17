
# Simple Calculator

# Assigning two values
num1 = input("Enter number 1: ")
num1 = int(num1)

num2 = input("Enter number 2: ")
num2 = int(num2)

# Checking data types
print(type(num1))
print(type(num2))

# Arithmetic Operations
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")
print("6. Exponentiation")
print("7. Floor Division")

# Selecting an operator
operator = input("Enter your choice (1-7): ")

# Performing operations
if operator == "1":
    result = num1 + num2
    print("Addition:", result)

elif operator == "2":
    result = num1 - num2
    print("Subtraction:", result)

elif operator == "3":
    result = num1 * num2
    print("Multiplication:", result)

elif operator == "4":
    result = num1 / num2
    print("Division:", result)

elif operator == "5":
    result = num1 % num2
    print("Modulus:", result)

elif operator == "6":
    result = num1 ** num2
    print("Exponentiation:", result)

elif operator == "7":
    result = num1 // num2
    print("Floor Division:", result)

else:
    print("Invalid Operator!")

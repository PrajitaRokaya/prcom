
# Calculator using Functions and Loop

# Creating a calculator function
def calculator():

    while True:
        # Taking two numbers from user
        num1 = int(input("Enter number 1: "))
        num2 = int(input("Enter number 2: "))

        # Displaying operations
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Exponentiation")
        print("7. Floor Division")
        print("8. Exit")

        # Taking operator input
        choice = input("Enter your choice: ")

        # Performing operations
        match choice:
            case '1':
                print("Addition:", num1 + num2)
            case '2':
                print("Subtraction:", num1 - num2)
            case '3':
                print("Multiplication:", num1 * num2)
            case '4':
                if num2 != 0:
                    print("Division:", num1 / num2)
                else:
                    print("Cannot divide by zero!")
            case '5':
                if num2 != 0:
                    print("Modulus:", num1 % num2)
                else:
                    print("Cannot divide by zero!")
            case '6':
                print("Exponentiation:", num1 ** num2)
            case '7':
                if num2 != 0:
                    print("Floor Division:", num1 // num2)
                else:
                    print("Cannot divide by zero!")
            case '8':
                print("Calculator Closed!")
                break

            case _:
                print("Invalid Input")

# Calling the function
calculator()


# Multiplication Table using Function

# Creating a function
def multiplication():

    # Taking number input from user
    num = int(input("Enter a number: "))

    # Printing multiplication table
    for i in range(1, 11):

        result = num * i

        print(num, "x", i, "=", result)


# Calling the function
multiplication()


# Even or Odd using Function

# Creating a function
def even_odd():

    # Taking number input
    num = int(input("Enter a number: "))

    # Checking even or odd
    if num % 2 == 0:
        print("The number is Even")
    else:
        print("The number is Odd")

# Calling the function
even_odd()

# Palindrome Number using Function

# Creating a function
def palindrome():

    # Taking number input from user
    num = input("Enter a number: ")

    # Reversing the number using slicing
    reverse = num[::-1]

    # Checking palindrome
    if num == reverse:
        print("The number is Palindrome")
    else:
        print("The number is not Palindrome")

# Calling the function
palindrome()

# [::-1] => reverses a string 
# num = "12321"
# reverse = num[::-1]

# print(reverse)


# Login System using Function

# Creating a dictionary of usernames and passwords
users = {
    "Prajita": "Ujjwal123",
    "Riwaj": "Riwaj123",
    "Mom": "Mom123",
    "Dad": "Dad123"
}

# Creating a login function
def login():

    # Taking username input
    username = input("Enter your username: ")

    # Taking password input
    password = input("Enter your password: ")

    # Checking username and password
    if username in users and users[username] == password:
        print("Login Successful!")
    else:
        print("Login Failed!")

# Calling the login function
login()


# Login Register System using Functions

# Creating an empty dictionary
users = {}

# Creating register function
def register():

    # Taking username input
    username = input("Enter your username: ")

    # Checking duplicate username
    if username in users:
        print("Username already exists!")
    else:
        # Taking password input
        password = input("Enter your password: ")

        # Storing username and password
        users[username] = password

        print("Registration Successful!")


# Creating login function
def login():

    username = input("Enter your username: ")   # Taking username input

    password = input("Enter your password: ")   # Taking password input

    # Checking login credentials
    if username in users and users[username] == password:       # users[username] = password this adds a new key value pair 
        print("Login Successful!")
    else:
        print("Login Failed!")

# Main program
while True:

    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    match choice:
        case '1':
            register()
        case '2':
            login()
        case '3':
            print("Thank you!")
            break

        case _:
            print("Invalid Input")


# Print Even Numbers from a List

# Creating a list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 20]

# Creating a function
def even_numbers():

    # Looping through the list
    for num in numbers:

        # Checking even numbers
        if num % 2 == 0:
            print(num)

# Calling the function
even_numbers()

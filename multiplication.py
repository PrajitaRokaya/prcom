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

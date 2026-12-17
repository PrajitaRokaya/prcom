# Login Register Program with ATM

# Creating a list named credentials

# The list contains dictionaries of registered users

# Each dictionary stores username, password and balance

credentials = [
    {"username": "Prajita", "password": "Prajita123", "balance": 1000},
    {"username": "Riwaj", "password": "Riwaj123", "balance": 2000},
    {"username": "Jit", "password": "Jit123", "balance": 3000},
    {"username": "Pramila", "password": "Pramila123", "balance": 4000}
]
# while True creates an infinite loop
# The program continues running until we use break
while True:
    choice = input("Enter 1 for register, 2 for login, 3 for exit: ")
# Taking input from the user to select an option

# match checks the value of choice
# It executes the matching case

    match choice:
        # Register
        case '1':
            username = input("Enter your username: ")  # Asking the user to enter a username
            
            # Checking whether the username already exists
            # The for loop checks every dictionary in credentials
            
            for cred in credentials:
                if cred.get("username") == username:
                    
                # .get("username") extracts the username from the dictionary
                # == compares the existing username with the entered username
                
                    print("Username already exists!")  # Displays a message if username already exists
                    break
            # for-else executes else only when the for loop
            # finishes without encountering break
            else:
                password = input("Enter your password: ") # Asking the user to enter a password
                
                # Creating a dictionary to store new user details
                dict_creds = {
                    "username": username,  # Stores the username
                    "password": password,  # Stores the password
                    "balance": 0           # Sets initial balance to zero
                }
                # append() adds the new dictionary to the credentials list
                credentials.append(dict_creds)
                print("Registration Successful!")  # Displays registration success message
                print(credentials)    # Displays all registered user details
         # Login
        case '2':
            username = input("Enter your username: ")   # Asking the user to enter their username
            password = input("Enter your password: ")   # Asking the user to enter their password
            
            # Checking all existing user dictionaries
            for cred in credentials:
                # Checking whether both username and password match
                # and operator requires both conditions to be True
                if cred.get("username") == username and cred.get("password") == password:
                    print("Login Successful!")     # Displays login success message
                    # ATM Menu
                    # This loop runs until the user exits the ATM menu
                    while True:
                        # Asking the user to select an ATM operation
                        choice_atm = input(
                            "Enter 1 to view balance, 2 to add balance, "
                            "3 to withdraw balance, 4 to exit: "
                        )
                        match choice_atm:    # Checking the selected ATM operation

                            # View Balance
                            case '1':
                                # Accessing and displaying the logged-in user's balance
                                print("Your balance is:", cred["balance"])

                            # Add Balance
                            case '2':
                                # Asking the user to enter the deposit amount
                                amount = int(input("Enter amount to deposit: "))

                                if amount > 0:  # Checking whether the amount is greater than zero
                                    # += adds the deposit amount to existing balance
                                    cred["balance"] += amount
                                    print("Amount added successfully!") # Displays deposit success message
                                    print("Updated balance:", cred["balance"])  # Displays the updated balance
                                else:
                                    # Displays message if amount is zero or negative
                                    print("Enter a valid amount!")

                            # Withdraw Balance
                            case '3':
                                amount = int(input("Enter amount to withdraw: "))  # Asking the user to enter the withdrawal amount
                                
                                 # Checking two conditions:
                                # 1. Amount must be greater than zero
                                # 2. Amount must not exceed available balance

                                if amount > 0 and amount <= cred["balance"]:
                                    # -= subtracts the withdrawal amount from balance
                                    cred["balance"] -= amount
                                    print("Withdrawal Successful!")  # Displays withdrawal success message
                                    print("Remaining balance:", cred["balance"])   # Displays the remaining balance

                                else:
                                    # Displays message for invalid amount or insufficient balance
                                    print("Insufficient balance or invalid amount!")
                            # Exit ATM
                            case '4':
                                print("Thank you for using ATM!") # Displays thank you message
                                # Stops the ATM while loop
                                # Returns to the main login/register menu
                                break
                            case _:
                                # Executes when the user enters an invalid ATM option
                                print("Invalid Input")
                    # Stops the login for loop after successful login
                    # Prevents checking other users            
                    break
            # for-else:
            # Executes only if the login for loop finishes without break
            # This means no matching username and password were found
            else:
                print("Login Failed!")    # Displays login failure message
        # Exit Program
        case '3':
            print("Thank you!")       # Displays thank you message
            
            # Stops the main while loop
            # Terminates the program
            break
        # Default Case
        case _:
            # Executes when the user enters an option other than 1, 2 or 3
            print("Invalid Input")

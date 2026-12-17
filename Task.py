# Creating list of usernames
usernames = ["Prajita", "Riwaj", "Prasan", "Pramila", "Jit"]

usernames = input("Enter your usernames: ")

# Checking username
if usernames in usernames:
    print("Usernames is present in the list.")
    
else:
    print("Usernames is not present in the list.")
    

# Creating a dictionary of usernames and passwords 

users = {
    "Prajita": "123",
    "Riwaj": "abc",
    "Prasan": "456",
    "Pramila": "efg",
    "Jit": "789,"
}

# Extracting usernames from dictionary
usernames = list(users.keys())
print(usernames)

# Taking username input from user
usernames = input("Enter your usernames: ")

# Checking username
if usernames in usernames:
    print("Usernames is present in the dictionary.")

else:
    print("Usernames is not present in the dictionary.")

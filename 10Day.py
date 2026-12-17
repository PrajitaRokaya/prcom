# File Handling

# Open the file => open(file_path, opening_mode)
# => content = read() => Returns the content of the file 
# write("String") => writes the content in the file 
# Close the file => close()


# file = open("abc.txt","r")
# content = file.read
# file.close()

# print(content)
# If file is open in read mode, but file doesnot exist, it throws an error

# file = open("abc.txt","w")
# file.write()
# file.close()
# If file is open in write mode, it erases previous content and only writes new content

# file = open("abc2.txt","a")
# file.write("Prajita Rokaya")     # Limitation write() argument must be str, not list [1,2,3,4]
# file.close()
# If file is opened in append mode but file doesnot exist, python creates a new file 
# It preserves previous content and append new content at the end of the file 

# JSON = JavaScript Object Notation 
# The structure of JSON is similar to dictionary, key:value pair, but python consider it as a string
# We cannot write JSON by using '', we should only use " "



# Login register using file handling 
import json

def operation(method):
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if method == 'register':
        dict_creds = {username:password}
        json_creds = json.dumps(dict_creds)
        file = open("credentials.txt","a")
        file.write(json_creds+"*")
        file.close()
        # loads() => converts Json into Dictionary
        # dumps() => converts Dictionary into JSON
    else:
        file = open("credentials.txt","r")
        content = file.read()
        file.close()
        # print(content)
        list_creds = content.split("*")
        for i in list_creds:
            if i != "":
                dict_i = json.loads(i)
                print(dict_i)
                print(type(dict_i))
                #  if dict_i.get("username") == username and dict_i.get("password") == password:
                if username in dict_i and dict_i.get(username)==password: 
                     print("Login Successful")
                     break
        else:
            print("Login Failed")
        # print(list_creds)
        
while True:
    choice = input("Enter 1 for register, 2 for login, 3 for exit: ")
    match choice:
        case '1':
            operation("register")
        case '2':
            operation("login")
        case '3':
            print("Thank you")
            break
        case _:
            print("Invalid Input")
            
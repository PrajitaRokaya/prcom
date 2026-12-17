import json

def atm_func(method, curr_balance, username):
    amount = float(input("Enter the amount: "))
    temp_creds = ""
    if method == "add":
        new_balance = curr_balance+amount
        file = open("credentials2.txt","r")
        content = file.read()
        file.close()
        list_creds = content.split("*")
        for i in list_creds:
                if i != "":
                    dict_i = json.loads(i)
                    if dict_i.get("username") == username:
                        balance = {"balance":new_balance}
                        dict_i.update(balance)
                        temp_creds += json.dumps(dict_i)+"*"
                    else:
                        temp_creds += json.dumps(dict_i)+"*"
        file = open("credentials2.txt","w")
        file.write(temp_creds)
        file.close()
    else:
        if amount > curr_balance:
            print("Insufficient amount")
            return
        new_balance = curr_balance-amount
        file = open("credentials2.txt","r")
        content = file.read()
        file.close()
        list_creds = content.split("*")
        for i in list_creds:
                        if i != "":
                            dict_i = json.loads(i)
                            if dict_i.get("username") == username:
                                balance = {"balance":new_balance}
                                dict_i.update(balance)
                                temp_creds += json.dumps(dict_i)+"*"
                            else:
                                temp_creds += json.dumps(dict_i)+"*"
        file = open("credentials2.txt","w")
        file.write(temp_creds)
        file.close()

def operation(method):
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if method == 'register':
        file = open("credentials2.txt","r")
        content = file.read()
        file.close()
        # print(content)
        list_creds = content.split("*")
        for i in list_creds:
            if i != "":
                dict_i = json.loads(i)
                if dict_i.get("username") == username:
                    print("Username already exixt. Try a new username")
                    return        
        dict_creds = {"username":username,"password":password,"balance":0}
        json_creds = json.dumps(dict_creds)
        file = open("credentials2.txt","a")
        file.write(json_creds+"*")
        file.close()
        # loads() => converts Json into Dictionary
        # dumps() => converts Dictionary into JSON
    else:
        file = open("credentials2.txt","r")
        content = file.read()
        file.close()
        # print(content)
        list_creds = content.split("*")
        is_login = False
        for i in list_creds:
            if i != "":
                dict_i = json.loads(i)
                print(dict_i)
                print(type(dict_i))
                #  if dict_i.get("username") == username and dict_i.get("password") == password:
                if dict_i.get("username") == username and dict_i.get("password")== password: 
                     print("Login Successful")
                     is_login = True
                     while True:
                         choice = input("Enter 1 to view balance, 2 to add balance, 3 to withdraw balance, 4 to eixt: ")
                         curr_balance =dict_i.get("balance")
                         match choice:
                             case '1':
                                 # print("Your current balance is ", curr_balnce) # view balance
                                 # formatted string => helps to write string and variable in same quotation mark 
                                 print(f"Your current balance is {curr_balance}")
                             case '2':
                                 atm_func("add", curr_balance, username) # add balance
                             case '3':
                                 atm_func("withdraw", curr_balance, username) # withdraw balance
                             case '4':
                                 print("Thank you for using our atm.")
                                 break
                             case _:
                                 print("Invalid Input")
        if not is_login:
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
            
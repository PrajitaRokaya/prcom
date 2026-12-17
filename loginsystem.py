credentials = []
dict_balance={}
while True:
    #strip()--> It is used for removing leading and trailing whitespace
    choice = input("Enter 1 for register, 2 for login and 3 for exit").strip()
    match choice:
        case '1':
            username =input("Enter the username:").strip()
            for cred in credentials:
                if username in cred:
                    print("Username already exists.")
                    break
            else:
                password =input("Enter the password:")
                dict_creds = {"username":username,"password":password,"balance":0}
                credentials.append({username:password})
                dict_balance.update({username:0})
                print("You've been registered")
        case '2':
            username = input("Enter your username:").strip()
            password = input("Enter your password:")
            for cred in credentials:
                    if cred.get(username)==password:
                        print("Login successful")
                        while True:
                            atm = input("Enter 1 for add balance, 2 for withdraw balance and 3 for view balance and 4 for logging out of the system").strip()
                            match atm:
                                case '1':
                                    amount = int(input("Enter amt you want to add"))
                                    current = dict_balance.get(username)
                                    dict_balance.update({username:current+amount})
                                    print("Your account has Rs.",dict_balance.get(username))
                                case '2':
                                    amount = int(input("Enter amt. you want to withdraw"))
                                    current = dict_balance.get(username)
                                    if(current<amount):
                                        print("Insufficient balance in your account")
                                        continue
                                    else:
                                        dict_balance.update({username:current-amount})
                                        print("Your new balance is Rs.",dict_balance.get(username))
                                case '3':
                                    print("You've Rs.",dict_balance.get(username),"balance in your account")
                                case '4':
                                    print("Log-out attempt")
                                    break
                                case _:
                                    print("You entered invalid choice")     
                        break   
            else:
                print("Login failed")
        case '3':
            print("Exit")
            break
        case _:
            print("You've made an invalid choice")

            
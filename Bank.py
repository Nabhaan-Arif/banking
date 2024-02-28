###IMPORTING BANK DETAILS     AND TIME MODULE
import time
from Bank_User_Details import *

with open(r"Bank_User_Details.py", "r") as file:
            user_det= file.readlines()



###------------RUNNING BANK-----------###

print("HELLO. WELCOME TO PYTHON BANK.", "\n"*2)


while True:
    try:
        account= input("Enter your name: ")
        pin= int(input("Enter your pin: "))

        logs= open(r"bank_logs.txt","a")
        
        for abc in details:

        #PERSON DETAILS
            if account.lower()==abc.name.lower() and pin==abc.pin:
                try:
                    for a in user_det:
                        if len(a)>=15:
                            for y in range(9,20):
                                if a[y:].startswith("bank('" + abc.name + "'"):
                                    z= y+4
                                    user_ind= user_det.index(a)
                                    user_list= list(eval(a[z:]))
                                    raise Exception
                except Exception:
                    pass
                            
                    
                while True:
                    d_or_w=input("Would you like to deposit or withdraw? ")

                    if d_or_w.lower()=="deposit" or d_or_w.lower()=="d" or d_or_w.lower()=="dep":
                        while True:
                            x= input("How much would you like to deposit? ")
                            try:
                                if x.lower()=="cancel":
                                    print("Transaction Cancelled")
                                    break
                                x=int(x)
                                break
                            except:
                                print("Invalid input. Try Again.\n")
                        if str(x).lower()=="cancel":
                            break
                            
                        if x<1:
                            print("Invalid amount")
                            break
                        else:
                            bal= abc.deposit(x)
                            abc.balance= bal
                            log_msg= abc.name + " has deposited " + str(x) + " amount. Their balance is " + str(bal) + time.strftime(". [ %d/%m/%Y  ;  %H:%M:%S ]\n")
                            logs.write(log_msg)
                        #adding to user details file
                            user_list[2]= bal
                            user_tuple= tuple(user_list)
                            user_det[user_ind]= user_det[user_ind][:z] + str(user_tuple) + "\n"
                            break

                    elif d_or_w.lower()=="withdraw" or d_or_w.lower()=="w" or d_or_w.lower()=="with":
                        while True:
                            x= input("How much would you like to withdraw? ")
                            try:
                                if x.lower()=="cancel":
                                    print("Transaction Cancelled")
                                    break
                                x=int(x)
                                break
                            except:
                                print("Invalid input. Try Again.\n")
                        if str(x).lower()=="cancel":
                            break
                        if x<1:
                            print("Invalid amount")
                            break
                        else:
                            if abc.balance-x >= 0:
                                bal= abc.withdraw(x)
                                abc.balance= bal
                                log_msg= abc.name + " has withdrawn " + str(x) + " amount. Their balance is " + str(bal) + time.strftime(". [ %d/%m/%Y  ;  %H:%M:%S ]\n")
                                logs.write(log_msg)
                            #adding to user details file
                                user_list[2]= bal
                                user_tuple= tuple(user_list)
                                user_det[user_ind]= user_det[user_ind][:z] + str(user_tuple) + "\n"
                                break
                            else:
                                print("Insufficient balance. Your current balance is", str(abc.balance)+". Please try again.")
                                break
                    elif d_or_w.lower()=="cancel":
                        print("Transaction Cancelled.")
                        break
                    else:
                        print("Invalid input. Try again.\n")

                break


        #CLOSE THE BANK/ END
            elif account=="END" and pin==9999:
                break

        #INVALID NAME OR PIN
        else:
            print("Invalid name or pin")
            print("\n")

        #THANK YOU        
        print("\n"*2)
        print("!!!!!Thank you!!!!!")
        print("\n"*5)
        with open(r"Bank_User_Details.py", "w") as file:
            file.writelines(user_det)
        logs.close()

        #CLOSE THE BANK/ END 2
        if account=="END" and pin==9999:
            break

    except ValueError:
        print("Invalid input. Try again")
        print("\n")
        continue

    else:
        abc=0 ;del abc
        x=0 ;del x
        bal=0 ;del bal




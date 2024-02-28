###IMPORTING TIME MODULE AND ADDING DEFINITIONS
import time

def deposit(x, y):
    bal= y
    bal= bal + x
    return bal
def withdraw(x):
    bal= user_list[2]
    bal= bal - x
    return bal
def transfer(x, y):
    bal= withdraw(x)
    bal2= deposit(x, y)
    return bal,bal2


###------------RUNNING BANK-----------###

print("HELLO. WELCOME TO PYTHON BANK.", "\n"*2)


while True:
    try:
        account= int(input("Enter your bank ID : "))
        if len(str(account))!=5:
            print("-- Invalid ID. The bank ID has 5 digits --\n")
            continue
        pin= input("Enter your pin : ")
        
        pin2=int(pin)
        del pin2

        logs= open(r"bank_logs.txt","a")
        bank_user_details= open('Bank_User_Details.txt')
        user_det= bank_user_details.readlines()


        for abc in user_det:
            user_list= eval(abc[8 :])
            abc_id= int(abc[2:7])
            abc_name= user_list[0]
            abc_pin= user_list[1]


        #PERSON DETAILS
            if account==abc_id and pin==abc_pin:
                user_ind= user_det.index(abc)        
                    
                while True:
                    print("1. Deposit")
                    print("2. Withdraw")
                    print("3. Transfer")
                    print("4. Check Balance")
                    d_or_w=input("Enter your choice : ")

                #####-------DEPOSIT-------#####
                    if d_or_w.lower()=='1' or "deposit".startswith(d_or_w.lower()):
                        while True:
                            x= input("How much would you like to deposit? ")
                            try:
                                if x.lower()=="cancel":
                                    print("-- Transaction Cancelled-- ")
                                    break
                                x=int(x)
                                break
                            except:
                                print("-- Invalid Input. Try Again --\n")
                        if str(x).lower()=="cancel":
                            break
                            
                        if x<1:
                            print("-- Invalid amount-- ")
                            break
                        else:
                            bal= deposit(x, user_list[2])
                            print(f"Mr./Mrs. {abc_name}, you have deposited {x} amount in your bank. Your account balance is {bal}")
                            log_msg= abc_name + "(id: " + str(abc_id) + ") has deposited " + str(x) + " amount. Their balance is " + str(bal) + time.strftime(". [ %d/%m/%Y  ;  %H:%M:%S ]\n")
                            logs.write(log_msg)
                        #adding to user details file
                            user_list[2]= bal
                            user_det[user_ind]= user_det[user_ind][:8] + str(user_list) + "\n"
                            break


                    #####-------WITHDRAW-------#####
                    elif d_or_w.lower()=='2' or "withdraw".startswith(d_or_w.lower()):
                        while True:
                            x= input("How much would you like to withdraw? ")
                            try:
                                if x.lower()=="cancel":
                                    print("-- Transaction Cancelled --")
                                    break
                                x=int(x)
                                break
                            except:
                                print("-- Invalid Input. Try Again --\n")
                        if str(x).lower()=="cancel":
                            break
                        if x<1:
                            print("-- Invalid amount --")
                            break
                        else:
                            if user_list[2]-x >= 0:
                                bal= withdraw(x)
                                print(f"Mr./Mrs. {abc_name}, you have withdrawn {x} amount from your bank. Your account balance is {bal}")
                                log_msg= abc_name + "(id:" + str(abc_id) + ") has withdrawn " + str(x) + " amount. Their balance is " + str(bal) + time.strftime(". [ %d/%m/%Y  ;  %H:%M:%S ]\n")
                                logs.write(log_msg)
                            #adding to user details file
                                user_list[2]= bal
                                user_det[user_ind]= user_det[user_ind][:8] + str(user_list) + "\n"
                                break
                            else:
                                print("-- Insufficient balance. Your current balance is", str(user_list[2])+". Please try again --")
                                break


                    #####-------TRANSFER-------#####
                    elif d_or_w.lower()=='3' or "transfer".startswith(d_or_w.lower()):
                        while True:
                            y= input("Enter bank ID of the person to transfer amount to : ")
                            try:
                                y=int(y)
                                if len(str(y))>5:
                                    print("-- Incorrect ID. The ID may contain only 5 digits --\n")
                                    continue
                            except:
                                if y.lower()=="cancel":
                                    print("-- Transaction Cancelled --")
                                    break
                                else:
                                    print("-- Incorrect ID --\n")
                                    continue

                            for abc2 in user_det:
                                user_list2= eval(abc2[8 :])
                                abc_id2= int(abc2[2:7])
                                abc_name2= user_list2[0]
                                if int(y)==abc_id:
                                    print("-- Invalid. You cannot transfer money to yourself --\n")
                                    break
                                
                                if int(y)==abc_id2:
                                    user_ind2= user_det.index(abc2)        

                                    print(f"You are about to transfer money to {abc_name2}(ID: {abc_id2})\n")
                                    while True:
                                        x= input("Enter amount to transfer : ")
                                        try:
                                            x=int(x)
                                            break
                                        except:
                                            if x.lower()=="cancel":
                                                print("-- Transaction Cancelled --")
                                                break
                                            else:
                                                print("-- Invalid Input. Try Again --")
                                                continue
                                    try:
                                        if x.lower()=="cancel":
                                            break
                                    except:
                                        pass
                                    
                                    if x<1:
                                        print("-- Invalid amount --")
                                        break
                                    else:
                                        if user_list[2]-x >= 0:
                                            while True:
                                                confirm= input(f"Are you sure you want to transfer {x} amount to {abc_name2}(ID:{abc_id2})? ")
                                                if 'yes'.startswith(confirm.lower()):
                                                    bal,bal2= transfer(x, user_list2[2])
                                                    print(f"Mr./Mrs. {abc_name}, you have transferred {x} amount to {abc_name2}. Your account balance is {bal}.\n")
                                                    log_msg= abc_name + "(id:" + str(abc_id) + ") has transferred " + str(x) + " amount to (id:" + abc_name2 + str(abc_id2) + "). The balance of (id:" + str(abc_id) + ") is " + str(bal) + " and of (id:" + str(abc_id2) + ") is " + str(bal2) + time.strftime(". [ %d/%m/%Y  ;  %H:%M:%S ]\n")
                                                    logs.write(log_msg)
                                                    #adding to user details file
                                                    user_list[2]= bal
                                                    user_list2[2]= bal2
                                                    user_det[user_ind]= user_det[user_ind][:8] + str(user_list) + "\n"
                                                    user_det[user_ind2]= user_det[user_ind2][:8] + str(user_list2) + "\n"
                                                    break

                                                elif 'no'.startswith(confirm.lower()):
                                                    print("-- Transaction Cancelled --\n")
                                                    break
                                                else:
                                                    print("-- Invalid Input. Try Again --\n")
                                                    continue
                                            break
                                        else:
                                            print("-- Insufficient balance. Your current balance is", str(user_list[2])+". Please try again --")
                                            break
                                        break

                            else:
                                print("-- User not found. Try again --\n")
                                continue
                            break
                        break
                    elif d_or_w.lower()=='4' or "check balance".startswith(d_or_w.lower()) or "balance".startswith(d_or_w.lower()):
                        print("Your current balance is", user_list[2], "\n")
                        continue
                        
                    elif d_or_w.lower()=="cancel":
                        print("-- Transaction Cancelled --")
                        break
                    else:
                        print("-- Invalid input. Try again --\n")

                break


        #CLOSE THE BANK/ END
            elif account==99999 and pin==99999999:
                break

        #INVALID NAME OR PIN
        else:
            print("-- Invalid ID or pin --")
            print("\n")
            continue

        #THANK YOU        
        print("\n"*2)
        print("!!!!!Thank you!!!!!")
        print("\n"*5)
        with open(r"Bank_User_Details.txt", "w") as file:
            file.writelines(user_det)
        logs.close()

        #CLOSE THE BANK/ END 2
        if account==99999 and pin==9999999999:
            break

    except ValueError:
        print("-- Invalid input. Try again. --")
        print("\n")
        continue

    else:
        abc= 0 ;del abc
        x=0 ;del x
        bal=0 ;del bal

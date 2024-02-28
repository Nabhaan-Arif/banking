###IMPORTING BANK DETAILS
from Bank_User_Details import *



###RUNNING BANK

print("HELLO. WELCOME TO PYTHON BANK.", "\n"*2)


while True:
    try:
        account= input("Enter your name: ")
        pin= int(input("Enter your pin: "))

        logs= open(r"bank_logs.txt","a")
        
        for abc in details:

        #PERSON DETAILS
            if account.lower()==abc.name.lower() and pin==abc.pin:
                d_or_w=input("Would you like to deposit or withdraw? ")

                if d_or_w=="deposit" or d_or_w=="d" or d_or_w=="dep":
                    x= int(input("How much would you like to deposit? "))
                    if x<1:
                        print("Invalid amount")
                    else:
                        bal= abc.deposit(x)
                        abc.balance= bal
                        log_msg= abc.name + " has deposited " + str(x) + " amount. Their balance is " + str(bal) + ". [  TIME : ??:??  ]\n"
                        logs.write(log_msg)

                elif d_or_w=="withdraw" or d_or_w=="w" or d_or_w=="with":
                    x= int(input("How much would you like to withdraw? "))
                    if x<1:
                        print("Invalid amount")
                    else:
                        if abc.balance-x >= 0:
                            bal= abc.withdraw(x)
                            abc.balance= bal
                            log_msg= abc.name + " has withdrawn " + str(x) + " amount. Their balance is " + str(bal) + ". [  TIME : ??:??  ]\n"
                            logs.write(log_msg)
                        else:
                            print("Insufficient balance. Your current balance is", str(abc.balance)+". Please try again.")
                else:
                    print("Invalid input. Try again.")
                    print("Transaction Cancelled.")
                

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
        logs.close()

        #CLOSE THE BANK/ END 2
        if account=="END" and pin==9999:
            break

    except:
        print("Invalid input. Try again")
        print("\n")
        continue

    else:
        abc=0 ;del abc
        x=0 ;del x
        bal=0 ;del bal




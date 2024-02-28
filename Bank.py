class bank:
    def __init__(self, name, pin, balance):
        self.name= name
        self.pin= pin
        self.balance= balance
    def deposit(self, x):
        bal= self.balance + x
        print(f"Mr./Mrs. {self.name}, you have deposited {x} amount in your bank. Your account balance is {bal}")
        return bal
    def withdraw(self, x):
        bal= self.balance - x
        print(f"Mr./Mrs. {self.name}, you have withdrawn {x} amount from your bank. Your account balance is {bal}")
        return bal

########----BANK DETAILS----##############
person1= bank("john", 1234, 10000)
person2= bank("mark", 4321, 20000)
person3= bank("ethan", 9876, 15000)
##########################################

details= [person1, person2, person3]

print("HELLO. WELCOME TO PYTHON BANK.", "\n"*2)


while True:
    try:
        account= input("Enter your name: ")
        pin= int(input("Enter your pin: "))

        logs= open(r"C:/Users/nabha/Desktop/Data Science/python/Bank/version 1.1 ; 6-6-2023/bank_logs.txt","a")
        
        for abc in details:

        #PERSON DETAILS
            if account.lower()==abc.name and pin==abc.pin:
                d_or_w=input("Would you like to deposit or withdraw? ")

                if d_or_w=="deposit":
                    x= int(input("How much would you like to deposit? "))
                    if x<1:
                        print("Invalid amount")
                    else:
                        bal= abc.deposit(x)
                        abc.balance= bal
                        log_msg= abc.name + " has deposited " + str(x) + " amount. Their balance is " + str(bal) + ". [  TIME : ??:??  ]\n"
                        logs.write(log_msg)

                elif d_or_w=="withdraw":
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




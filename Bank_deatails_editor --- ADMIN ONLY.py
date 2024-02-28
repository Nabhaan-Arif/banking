
__username= "name"         #temp username
__password= "pass"         #temp password
incorrect=0
access= False

while True:
    if incorrect==3:
            print("You have typed the password wrong 3 times and hence have been permenantly locked out. Please contact authorities for more.")
            break

    username= input("Username   : ")
    password= input("Password   : ")

    if username==__username and password==__password:
        access=True
        print("Successful Login!\n")
        break
    else:
        print("Incorrect username or password. Please try again. \n")
        incorrect+=1
#---while loop end---#

while access==True:
    try:
        print("Press 1 to add a user.")
        print("Press 2 to remove a user.")
        print("Press 3 to show all the current users and their details.")
        print("Press 4 to exit.")
        x= int(input())
        print("\n"*2)
    except:
        print("Invalid Input.\n")
        continue

    if x==1 or x==2 or x==3:
        ###Open and read the bank user details file
        with open(r"Bank_User_Details.py", "r") as file:
            lines= file.readlines()

    ###OPTION 1
    if x==1:


        ###Entering new person information
        num= 1
        for a in lines:
            if a.startswith("person") and a[6]==str(num):
                num+=1
            elif a.startswith("person") and a[6]!=str(num):
                break
            
        print("\nThe following person will be registered as person"+ str(num))
        name= input("Enter the name: ")
        name= name.replace(name[0], name[0].upper())
        name= name.replace(name[1:], name[1:].lower())

        #--cancel--#
        if name.lower()=="cancel":
            print("Request cancelled.\n")
            continue
        #--cancel--#
        
        while True:
            try:
                pin= input("Enter the pin: ")

                #--cancel--#
                if pin.lower()=="cancel":
                    break
                #--cancel--#

                pin = int(pin)
                    
                if len(str(pin))!=4:
                    print ("Pin must be 4 digits.")
                    continue
                break
            except:
                print("Invalid Input.\n")
        #---while loop end---#
        #--cancel--#
        if str(pin).lower()=="cancel":
            print("Request cancelled.\n")
            continue
        #--cancel--#
        
        while True:
            try:    
                bal= input("Enter the amount: ")

                #--cancel--#
                if bal.lower()=="cancel":
                    break
                #--cancel--#

                bal=int(bal)
                break
            except:
                print("Invalid input.\n")
        #---while loop end---#

        #--cancel--#
        if str(bal).lower()=="cancel":
            print("Request cancelled.\n")
            continue
        #--cancel--#

        for a in lines:
            if a.startswith("person"+str(num-1)):
                index1= lines.index(a)
        index2= lines[-1].index(str(num-1)) + 1
        lines.insert(index1 + 1, "person" + str(num) + '= bank("' + name + '", ' + str(pin) + ", " + str(bal) + ")\n")
        lines[-1] = lines[-1][:index2] + ", person"+ str(num) + lines[-1][index2:]

        for a in range(50000000):
            if a==1:
                print("...processing... Please wait.")
            if a==50000000-1:
                print("New user successfully added!!")
                print("------------------------------")
                print("User Name : ", name)
                print("User Pin : ****")
                print("User Balance : ", bal)
                print("------------------------------")

        with open(r"Bank_User_Details.py", "w") as file:
            file.writelines(lines)

        print("\n"*3)

    ###OPTION 2
    elif x==2:
        while True:
            remove= input("Enter which option number to remove : ")
            remove= remove.lower()
            if remove.startswith("person"):
                remove= remove[-1]
            elif remove=="cancel":
                break
            
            try:
                if int(remove)>0:
                    pass
                else:
                    print("Invalid option.\n")
                    continue
            except:
                print("Invalid option.\n")
                continue


            for a in lines:
                if a.startswith("person"+remove):
                ###--confirmation--###
                    t= eval(a[a.index("bank") + 4:])
                    rem= "\n " + a[:a.index("=")] + "----  name: " + t[0] + " \t\t\tpin: " + str(t[1]) + " \tbalance: " + str(t[2])
                    print(rem)
                    x= input("Are you sure you want to remove this person? ")

                    if x=="yes" or x=="y":
                        pass
                    elif x=="no" or x=="n":
                        break

            
                ###--confirmation end--###

                #Removing the person
                    lines.remove(a)
                    lines[-1]= lines[-1].replace(", person" + remove, "")

                    print("Successfully removed person", remove, "\n"*2)

                    with open(r"Bank_User_Details.py", "w") as file:
                        file.writelines(lines)
                    break
                
            else:
                print("User not found.\n")
                continue

            if x=="no" or x=="n":
                print("Cancelled.\n")
                continue
            break

        #---while loop end---#
            
        if remove=="cancel":
            print("Request cancelled.\n")
            
    #---while loop end---#

    ###OPTION 3
    elif x==3:
        for a in lines:
            if a.startswith("person"):
                t= eval(a[a.index("bank") + 4:])
                print(a[:a.index("=")] + "----  name:", t[0], "\t\t\tpin:", t[1], "\tbalance:", t[2])
        print("\n")

    ###OPTION 4       
    elif x==4:
        break

    else:
        print("Invalid Input.\n")

#---while loop end---#

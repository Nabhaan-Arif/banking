
__username= "name"         #temp username
__password= "pass"         #temp password
incorrect=0
access= False

while True:
    username= input("Username   : ")
    password= input("Password   : ")

    if username==__username and password==__password:
        access=True
        print("Successful Login!\n")

        ###Open and read the bank user details file
        with open(r"Bank_User_Details.py", "r") as file:
            lines= file.readlines()
            
        break
    else:
        print("Incorrect username or password.\n")
        incorrect+=1
        
        if incorrect==3:
            print("You have typed the password wrong 3 times and hence have been permenantly locked out.")
            input()
            break
        #'x' is the timer before you can type the password again
        x=5
        for a in range(x,-1,-1):
            for i in range(11111111):
                if i==0:
                    print("Please try again in", x, "sec.  ", end="\r")
                    x-=1 
                if i==11111110:
                    pass
        print('                                 ')
            
        
#---while loop end---#

while access==True:
    try:
        print("Press 1 to add a user.")
        print("Press 2 to remove a user.")
        print("Press 3 to edit user details.")
        print("Press 4 to show all the current users and their details.")
        print("Press 5 to exit.")
        x= int(input())
        print("\n"*2)
    except:
        print("Invalid Input.\n")
        continue

    ###OPTION 1
    if x==1:


        ###Entering new person information
        num= 1
        for a in lines:
            if a.startswith("person") and a[6]==str(num):
                num+=1
            elif a.startswith("person") and a[6:8]==str(num):
                num+=1
            elif a.startswith("person") and a[6:9]==str(num):
                num+=1
            elif a.startswith("person") and a[6:10]==str(num):
                num+=1
            elif a.startswith("person") and a[6]!=str(num) and a[6:8]!=str(num) and a[6:9]!=str(num) and a[6:10]!=str(num):
                break
        while True:    
            print("\nThe following person will be registered as person"+ str(num))
            name= input("Enter the name: ")
            name= name.replace(name[0], name[0].upper())
            name= name.replace(name[1:], name[1:].lower())

            if name.isalpha()==False:
                print("You may only have letters in the name. Please try again.\n")
                continue
            
            #--cancel--#
            if name.lower()=="cancel":
                print("Request cancelled.\n")
                break
            #--cancel--#

            for a in lines:
                if len(a)>=15:
                    if a[9:].startswith("bank('" + name + "',") or a[10:].startswith("bank('" + name + "',"):
                        print("Given person name already exists. Try again.")
                        break
                    if  a[11:].startswith("bank('" + name + "',") or a[12:].startswith("bank('" + name + "',"):
                        print("Given person name already exists. Try again.")
                        break
            else:
                break
        #---while loop end---#

        #--cancel--#
        if name.lower()=="cancel":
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
            elif num==1:
                index1= 13
                
        index2= lines[-1].index(str(num-1))
        if len(str(num-1))==1:
            index2+= 1
        elif len(str(num-1))==2:
            index2+= 2
        elif len(str(num-1))==3:
            index2+= 3
        elif len(str(num-1))==4:
            index2+= 4
            
        lines.insert(index1 + 1, "person" + str(num) + "= bank('" + name + "', " + str(pin) + ", " + str(bal) + ")\n")
        lines[-1] = lines[-1][:index2] + ", person" + str(num) + lines[-1][index2:]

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
            if remove.startswith("person "):
                remove= remove[7:]
            elif remove.startswith("person"):
                remove= remove[6:]
            elif remove=="cancel":
                break
            
            try:
                if int(remove)>0:
                    pass
                else:
                    print("Invalid option.\n")
                    continue
            except:
                remove= remove.replace(remove[0], remove[0].upper())
                remove= remove.replace(remove[1:], remove[1:].lower())
                for a in lines:
                    if a[9:].startswith("bank('" + remove + "',"):
                        remove= a[6]
                        break
                    elif a[10:].startswith("bank('" + remove + "',"):
                        remove= a[6:8]
                        break
                    elif  a[11:].startswith("bank('" + remove + "',"):
                        remove= a[6:9]
                        break
                    elif a[12:].startswith("bank('" + remove + "',"):
                        remove= a[6:10]
                        break
                else:
                    print("Invalid option.\n")
                    continue


            for a in lines:
                if a.startswith("person"+remove):
                ###--confirmation--###
                    t= eval(a[a.index("bank") + 4:])
                    rem= "\n " + a[:a.index("=")] + "----  name: " + t[0] + " \t\t\tpin: " + str(t[1]) + " \tbalance: " + str(t[2])
                    print(rem)
                    while True:
                        x= input("Are you sure you want to remove this person? ")

                        if x.lower()=="yes" or x.lower()=="y":
                            break
                        elif x.lower()=="no" or x.lower()=="n":
                            break
                        #--cancel--#
                        elif x.lower()=="cancel":
                            print("Request Cancelled.\n")
                            break
                        #--cancel--#
                        else:
                            print("Invalid Option. Type 'yes' or 'no'\n")
                            continue
                    if x.lower()=="no" or x.lower()=="n":
                        break
                    #--cancel--#
                    elif x.lower()=="cancel":
                        break
                    #--cancel--#
                            
            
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

            #--cancel--#
            if x.lower()=="cancel":
                break
            #--cancel--#
            
            elif x=="no" or x=="n":
                print("Cancelled.\n")
                continue
            break

        #---while loop end---#
            
        if remove=="cancel":
            print("Request cancelled.\n")
            
    #---while loop end---#
    ###OPTION 3
    elif x==3:
##        while True:
##            edit= input("Enter the person to edit: ")
##            edit= edit.lower()
##            if edit.startswith("person"):
##                edit= edit[-1]
##            elif remove=="cancel":
##                break
##            
##            try:
##                if int(remove)>0:
##                    pass
##                else:
##                    print("Invalid option.\n")
##                    continue
##            except:
##                print("Invalid option.\n")
##                continue
        
        print("Currently Unavailable.\n\n")



            
    ###OPTION 4
    elif x==4:
        for a in lines:
            if a.startswith("person"):
                t= eval(a[a.index("bank") + 4:])
                print(a[:a.index("=")] + "----  name:", t[0], "\t\t\tpin:", "***"+ str(t[1])[-1], "\tbalance:", t[2])
        print("\n")

    ###OPTION 5      
    elif x==5:
        break



    else:
        print("Invalid Input.\n")

#---while loop end---#

    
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
        with open(r"stored_data/Bank_User_Details.txt", "r") as file:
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


x=0; del x
a=0; del a




while access==True:
    try:
        print("\nPress 1 to add a user.")
        print("Press 2 to search for a user.")
        print("Press 3 to show all the current users and their details.")
        print("Press 4 to exit.")
        y= int(input())
        print("\n"*2)
    except:
        print("-- Invalid Input --\n")
        continue

    ###OPTION 1
    if y==1:


        ###Entering new person information
        num= 10001
        for a in lines:
            if a.startswith("__"):
                if a[2:7]==str(num):
                    num+=1
                elif a[2:7]!=str(num):
                    break
        if num==100000:
            print("-- MAX NUMBER OF USERS REACHED --")
            continue
        
        while True:    
            print("\nThe following person will be registered with the ID "+ str(num) + '.')
            name= input("Enter the name: ")
            name= name.replace(name[0], name[0].upper())
            name= name.replace(name[1:], name[1:].lower())

            name= list(name)
            for a in range(len(name)):
                if name[a]==' ':
                    name[a+1] = name[a+1].upper()
                elif name[a]=='.':
                    name[a-1] = name[a-1].upper()
            name= "".join(name)

            name2= name.replace('.', '')
            name2= name2.replace(' ','')
            if name2.isalpha()==False:
                print("You may only have letters in the name. Please try again.\n")
                continue
            del name2
            if len(name)>20:
                print("The max amount of characters is 20. Please try again.\n")
                continue
            
            #--cancel--#
            if name.lower()=="cancel":
                print("-- Request Cancelled --\n")
                break
            #--cancel--#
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

                pin2 = int(pin)
                del pin2
                    
                if len(pin)!=4:
                    print ("--Invalid. Pin must be 4 digits --\n")
                    continue
                break
            except:
                print("-- Invalid Input --\n")
        #---while loop end---#
        #--cancel--#
        if pin.lower()=="cancel":
            print("-- Request cancelled --\n")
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
                print("-- Invalid Input --\n")
        #---while loop end---#

        #--cancel--#
        if str(bal).lower()=="cancel":
            print("-- Request cancelled --\n")
            continue
        #--cancel--#

        for a in lines:
            if a.startswith("__"+str(num-1)+'='):
                index1= lines.index(a) + 1
        if num==10001:
            index1= 0
            
        lines.insert(index1 , "__" + str(num) + "=['" + name + "', '" + pin + "', " + str(bal) + "]\n")

        for a in range(40000000):
            if a==1:
                print("...processing... Please wait.")
            if a==40000000-1:
                print("!!! New user successfully added !!!")
                print("-----------------------------------")
                print("Bank ID      : ", num)
                print("User Name    : ", name)
                print("User Pin     :  ****")
                print("User Balance : ", bal)
                print("-----------------------------------")

        with open(r"stored_data/Bank_User_Details.txt", "w") as file:
            file.writelines(lines)

        print("\n"*3)

    ###OPTION 2
    elif y==2:
        while True:
            person= input("Enter person to search for (Please enter person's bank ID to select) : ")
            person= person.lower()
            if person=="cancel":
                break

            if person=='':
                print("-- Invalid Option --\n")
                continue
            
            try:
                if int(person)>10000 and int(person)<=99999:
                    pass
                else:
                    print("-- Invalid Option --\n")
                    continue
            except:
                person= person.replace(person[0], person[0].upper())
                person= person.replace(person[1:], person[1:].lower())

                temp=0
                for a in lines:
                    if person.lower() in a[9:a.index("',")].lower():
                        t= eval(a[8:])
                        space= "                         "
                        for i in range(len(t[0])):
                            space= space[0:-1]
                        rem= "\n ----- ID: " + a[2:7] + " \tname: " + t[0] + space + "pin: " + str(t[1]) + " \tbalance: " + str(t[2])
                        print(rem, end='')
                        temp= 1
                if temp==0:
                    print("-- User Not Found --\n")
                    continue

                del temp
                print("\nThats all of the matching results.\n")
                continue


            for a in lines:
                if a.startswith("__"+person):
                    t= eval(a[8:])
                    rem= "\n ----- ID: " + a[2:7] + " \tname: " + t[0] + " \t\t\tpin: " + str(t[1]) + " \tbalance: " + str(t[2])
                    break
            else:
                print("-- User Not Found --\n")
                continue
            
            while True:
                print(rem)
                print("\nPress 1 to edit user details.")
                print("\nPress 2 to remove user.")
                print("\nPress 3 to cancel.")
                xx= input()

            ##Editing user details
                while xx=='1':
                    temp= 0
                    
                    print("\n"+rem)
                    x= input("Would you like to edit the name or pin? ")
                    
                    if "name".startswith(x):
                        while True:
                            print("The current name is", t[0])
                            name= input("Enter new name : ")
                            if name.lower()== "cancel":
                                print("-- Request Cancelled --\n")
                                x= "cancel"
                                break

                            name= name.replace(name[0], name[0].upper())
                            name= name.replace(name[1:], name[1:].lower())

                            name= list(name)
                            for i in range(len(name)):
                                if name[i]==' ':
                                    name[i+1] = name[i+1].upper()
                                elif name[i]=='.':
                                    name[i-1] = name[i-1].upper()
                            name= "".join(name)

                            name2= name.replace('.', '')
                            name2= name2.replace(' ','')
                            if name2.isalpha()==False:
                                print("You may only have letters in the name. Please try again.\n")
                                continue
                            del name2
                            if len(name)>20:
                                print("The max amount of characters is 20. Please try again.\n")
                                continue
                            t[0]= name
                            lines[lines.index(a)]= a[:8]+ str(t) + "\n"
                            with open(r"stored_data/Bank_User_Details.txt", "w") as file:
                                file.writelines(lines)
                            print("\n!- Successfully changed your name -!\n\n")
                            done=0
                            x=''             #to make sure tht it doesnt loop
                            break
                        

                    elif "pin".startswith(x):
                        while True:
                            old_pin= input("Enter old pin : ")
                            if old_pin==t[1]:
                                temp= 1
                                break
                            elif old_pin== "cancel":
                                print("-- Request Cancelled --\n")
                                x="cancel"
                                break                          
                            else:
                                print("-- Incorrect Pin --\n")
                                continue
                            
                        while temp==1:
                            new_pin= input("\nEnter new pin : ")
                            if new_pin.lower()=="cancel":
                                print("-- Request Cancelled --\n")
                                x= "cancel"
                                break
                            
                            try:
                                kk= int(new_pin)
                                del kk
                                if len(new_pin)!=4:
                                    print("-- Invalid Input. Pin must be 4 digits --")
                                    continue
                            except:
                                print("-- Invalid Input. Pin must be 4 digits --")
                                continue
                            new_pin2= input("Enter new pin again : ")

                            if new_pin2.lower()=="cancel":
                                print("-- Request Cancelled --\n")
                                x= "cancel"
                                break
                            
                            if new_pin!=new_pin2:
                                print("-- Pins do not match. Try again --")
                                continue
                            else:
                                t[1]= new_pin
                                lines[lines.index(a)]= a[:8]+ str(t) + "\n"
                                with open(r"stored_data/Bank_User_Details.txt", "w") as file:
                                    file.writelines(lines)
                                print("\n!- Successfully changed your pin -!\n\n")
                                temp=0
                                done=0
                                break
                                
                                
                    elif x== "cancel":
                        print("-- Request Cancelled --")
                        break
                    else:
                        print("-- Invalid Input --")
                        continue
                    break
            

            ##Removing user
                while xx=='2':
                    
                    print("\n"+rem)
                    x= input("Are you sure you want to remove this person? ")

                    if x.lower()=="yes" or x.lower()=="y":
                    #Actually Removing the person
                        lines.remove(a)

                        with open(r"stored_data/Bank_User_Details.txt", "w") as file:
                            file.writelines(lines)
                        print("Successfully removed person", person, "\n"*2)
                        done=0
                        break
                    elif x.lower()=="no" or x.lower()=="n":
                        print("-- Cancelled --\n")
                        break
                    #--cancel--#
                    elif x.lower()=="cancel":
                        print("-- Request Cancelled --\n")
                        break
                    #--cancel--#
                    else:
                        print("-- Invalid Option. Type 'yes' or 'no' --\n")
                        continue
                try:
                    if done==0:
                        del done
                        break
                except:
                    pass
                
                if xx=='3':
                    xx="cancel"
                #--cancel--#
                try:
                    if x.lower()=="cancel":
                        break
                except:
                    x=''
                #--cancel--#
                if xx.lower()=="cancel":
                    print("-- Request Cancelled --\n")
                    break
                
                if xx.lower() not in ['1','2','3','cancel']:
                    print("\n-- Invalid Option --\n")
                

            #--cancel--#
            if x.lower()=="cancel" or xx.lower()=="cancel":
                break
            #--cancel--#
            if x.lower()== 'no' or x.lower()=='n':
                continue
            break

        #---while loop end---#
            
        if person=="cancel":
            print("-- Request Cancelled --\n")
            
    #---while loop end---#


            
    ###OPTION 3
    elif y==3:
        for a in lines:
            if a.startswith("__"):
                t= eval(a[8:])
                space= "                         "
                for i in range(len(t[0])):
                    space= space[0:-1]
                print(a[2:7] + "----  name:", t[0], space, "pin:", "***"+ str(t[1])[-1], "\tbalance:", t[2])
        print("\n")

    ###OPTION 4      
    elif y==4:
        break



    ###NONE OF THE OPTIONS
    else:
        print("Invalid Input.\n")

#---while loop end---#

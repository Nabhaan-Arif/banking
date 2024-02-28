from tkinter import *
from tkinter import messagebox
import time

####======================================== FUNCTIONS =======================================####

##--------------- CREATE A WINDOW ----------------##
def create():
    x= Tk()
    x.title('Python Bank')
    desktop_width= x.winfo_screenwidth()
    desktop_height= x.winfo_screenheight()
    width_center= int(desktop_width/2 - 1100/2)
    height_center= int(desktop_height/2 - 600/2)
    x.geometry(f'1100x600+{width_center}+{height_center}')
    x.configure(bg='#6280b6')                
    return x

##-------------------- LOGIN -------------------##
def login():
    try:
        account= int(_id.get())
        if len(str(account))!=5:
            iflogin.set("-- Invalid ID. The bank ID has 5 digits --")
        pin= _pass.get()
        pin2=int(pin)
        del pin2
        bank_user_details= open('stored_data/Bank_User_Details.txt')
        user_det= bank_user_details.readlines()
        bank_user_details.close()

    ## Checking for user
        for abc in user_det:
            user_list= eval(abc[8 :])
            abc_id= int(abc[2:7])
            abc_name= user_list[0]
            abc_pin= user_list[1]
            abc_bal= user_list[2]
            globals().update(locals())
            
            if account==abc_id and pin==abc_pin:
                user_ind= user_det.index(abc)
                globals().update(locals())
                screen.destroy()
                page2()
                break
        else:
            raise Exception
    except:
        iflogin.set('---Invalid ID or pin---')

##-------------------- DEPOSIT -------------------##
def b_deposit():
    pg=3
    global option
    option= 'deposit'
    screen2.destroy()
    page3()

##-------------------- WITHDRAW ------------------##

def b_withdraw():
    pg=3
    global option
    option= 'withdraw'
    screen2.destroy()
    page3()

##-------------------- TRANSFER ------------------##
def b_transfer():
    pg=3
    global option
    option= 'transfer'
    screen2.destroy()
    page3()

##--------------- CHECKING BALANCE ----------------##
def b_balance():
    messagebox.showinfo('YOUR BALANCE', 'Your Current Balance is ' + str(abc_bal))

##--------------- WITHDRAW AND DEPOSIT PROCESS ----------------##
def dep_with_process():
    global abc_bal
    
    ## WITHDRAWING ##
    if option=='withdraw' and x>0:
        if x>50000:
            messagebox.showwarning("INVALID", "Sorry, the max withdraw amount is 50000")
        elif x>abc_bal:
            messagebox.showwarning("INVALID", "Sorry, insufficient balance.")
        else:
            c= messagebox.askquestion("CONFIRM", f"Are you sure you want to withdraw ${str(x)}?")
            if c=='yes':
            #withdrawing
                bal= abc_bal
                bal= bal - x
                log_msg= f"{abc_name} (id: {str(abc_id)} ) has withdrawn {str(x)} amount. Their balance is {str(bal)}" + time.strftime(". [ %d/%m/%Y  ;  %H:%M:%S ]\n")
                with open("stored_data/bank_logs.txt", "a") as logs:
                    logs.write(log_msg)
                    
            #adding to user details file
                user_list[2]= bal
                abc_bal = bal
                user_det[user_ind]= user_det[user_ind][:8] + str(user_list) + "\n"
                with open(r"stored_data/Bank_User_Details.txt", "w") as file:
                    file.writelines(user_det)

            #going to page 4
                screen3.destroy()
                page4()
            else:
                pass

    ## DEPOSITING ##
    elif option=='deposit' and x>0:
        if x>50000:
            messagebox.showwarning("INVALID", "Sorry, the max deposit amount is 50000")
        else:
            c= messagebox.askquestion("CONFIRM", f"Are you sure you want to deposit ${str(x)}?")
            if c=='yes':
            #depositing
                bal= abc_bal
                bal= bal + x
                log_msg= f"{abc_name} (id: {str(abc_id)} ) has deposited {str(x)} amount. Their balance is {str(bal)}" + time.strftime(". [ %d/%m/%Y  ;  %H:%M:%S ]\n")
                with open("stored_data/bank_logs.txt", "a") as logs:
                    logs.write(log_msg)
                    
            #adding to user details file
                user_list[2]= bal
                abc_bal = bal
                user_det[user_ind]= user_det[user_ind][:8] + str(user_list) + "\n"
                with open(r"stored_data/Bank_User_Details.txt", "w") as file:
                    file.writelines(user_det)

            #going to page 4
                screen3.destroy()
                page4()
                
            else:
                pass
            
    else:
        raise ValueError

    globals().update(locals())

##------------------ TRANSFER PROCESS -------------------##            
def tran_process():
    global x
    global abc_name2
    global abc_id2
    y=_transfer_id.get()
    try:
        y=int(y)
        if len(str(y))!=5:
            messagebox.showwarning("INVALID", "Sorry, the ID should be 5 digits")
            return
    except ValueError:
        messagebox.showwarning("INVALID", "Sorry, the ID contains only digits")
        return

    for abc2 in user_det:
        user_list2= eval(abc2[8 :])
        abc_id2= int(abc2[2:7])
        abc_name2= user_list2[0]
        if int(y)==abc_id:
            messagebox.showwarning("INVALID", "Sorry, you cannot transfer money to yourself")
            return

        #transfer amount
        if int(y)==abc_id2:
            user_ind2= user_det.index(abc2)
            try:
                x=int(_transfer_amount.get())
                
            except ValueError:
                messagebox.showwarning("INVALID", "Sorry, invalid amount")
                return
            
            if x<1:
                messagebox.showwarning("INVALID", "Sorry, invalid amount")
                return
            if x>50000:
                messagebox.showwarning("INVALID", "Sorry, the max transfer amount is 50000")
                return

            #transferring
            else:
                if user_list[2]-x >= 0:
                    confirm= messagebox.askquestion("       CONFIRM       ", f"Are you sure you want to transfer {x} amount to {abc_name2} (ID:{abc_id2})? ")
                    if confirm=='yes':
                        bal= user_list[2] - x
                        bal2= user_list2[2] + x
                        log_msg= abc_name + "(id:" + str(abc_id) + ") has transferred " + str(x) + " amount to (id:" + abc_name2 + str(abc_id2) + "). The balance of (id:" + str(abc_id) + ") is " + str(bal) + " and of (id:" + str(abc_id2) + ") is " + str(bal2) + time.strftime(". [ %d/%m/%Y  ;  %H:%M:%S ]\n")
                        with open("stored_data/bank_logs.txt", "a") as logs:
                            logs.write(log_msg)
                            
                        #adding to user details file
                        user_list[2]= bal
                        user_list2[2]= bal2
                        user_det[user_ind]= user_det[user_ind][:8] + str(user_list) + "\n"
                        user_det[user_ind2]= user_det[user_ind2][:8] + str(user_list2) + "\n"
                        with open(r"stored_data/Bank_User_Details.txt", "w") as file:
                            file.writelines(user_det)

                        #going to page 4
                        screen3.destroy()
                        page4()

                    elif confirm=='no':
                        messagebox.showinfo("CANCELLED", "    Transaction Cancelled    ")
                        break
                else:
                    messagebox.showwarning("INSUFFICIENT BALANCE", "Sorry, your current balance is", str(user_list[2])+". Please try again --")
                    break

    else:
        messagebox.showwarning("INVALID", "Sorry, user not found.")

    globals().update(locals())
        

##------------------- AMOUNT --------------------##
def amount_100():
    global x
    x= 100
    dep_with_process()

def amount_500():
    global x
    x= 500
    dep_with_process()

def amount_1000():
    global x
    x= 1000
    dep_with_process()

def amount_2000():
    global x
    x= 2000
    dep_with_process()

def amount_5000():
    global x
    x= 5000
    dep_with_process()
        
def amount_custom():
    def enter():
        global x
        try:
            x=int(amount.get())
            dep_with_process()
            
        except ValueError:
            ifinvalid.set("-- Invalid Input --")
        
    arrows= Label(screen3, text= "> > >", font= 'Calibri 17 bold', bg='#6280b6').place(x=800, y=470)
    amount= Entry(master= screen3, width=20)
    enter= Button(screen3, text= "ENTER", command=enter)
    amount.place(x=850, y=475)
    enter.place(x=890, y=500)

    ifinvalid= StringVar()
    invalidcheck= Label(screen3, text= "", font= 'Calibri 17',
                     fg='red', bg='#6280b6', textvariable= ifinvalid).place(x=835, y=530)

#--------------------------------------------------##


####======================================== PAGES =======================================####
def page1():
    pg=1
    global screen
    screen= create()
    ## WELCOME TO PYTHON BANK ##
    python_bank= Label(master=screen, text= "WELCOME TO PYTHON BANK", font='Fixedsys 39 bold', bg='#6280b6')
    logo= PhotoImage(file='stored_data/python.png')
    logopic= Label(screen, image=logo, bg='#6280b6')
    python_bank.pack(pady=20)
    logopic.pack(pady=30)


    ## LOGIN FRAME ##
    login_frame= Frame(master=screen, bg='#6280b6')
    _id= Entry(master= login_frame, width='40', justify='center')
    _id.insert(0, 'ID')
    _pass= Entry(master= login_frame, width='40', justify='center')
    _pass.insert(0, "password")
    enter_button= Button(master=login_frame, text= 'ENTER', font='calibri 10 bold',
                   command= login, width= '20', bg='black' ,fg='white')
    _id.pack(pady= 5)
    _pass.pack(pady=5)
    enter_button.pack(pady= 10)
    login_frame.pack(pady= 30)
    #output
    iflogin= StringVar()
    output= Label(master= screen, text= '', font= 'Arial 15',
                  textvariable= iflogin, fg='red', bg='#6280b6')
    output.pack()
    globals().update(locals())
    screen.mainloop()

#-----------------------------------------------------------------

def page2():
    pg= 2
    global screen2
    screen2= create()

    def cancel():
        screen2.destroy()
        page1()

    ## TITLE ##
    welcome= Label(screen2, text= "- Welcome Back " + abc_name + " -", font= 'Fixedsys 36 bold', bg='#6280b6')
    welcome.pack(pady=40)

    ## OPTIONS ##
    options_frame= Frame(master= screen2, bg='#6280b6', width=600, height=320)
    
    withdraw= Button(options_frame, text='Withdraw', font='Calibri 20 bold', command= b_withdraw,
                     width=14, height=2, bg='black', fg='white').place(x= 10, y=10)
    deposit= Button(options_frame, text='Deposit', font='Calibri 20 bold', command= b_deposit,
                    width=14, height=2, bg='black', fg='white').place(x= 400, y=10)
    transfer= Button(options_frame, text='Transfer', font='Calibri 20 bold', command= b_transfer,
                     width=14, height=2, bg='black', fg='white').place(x=10, y=220)
    c_balance= Button(options_frame, text='Check Balance', font='Calibri 20 bold', command= b_balance,
                      width=14, height=2, bg='black', fg='white').place(x= 400, y=220)

    options_frame.pack(pady=40)

    cancel= Button(screen2, text= "CANCEL", font= 'Calibri 15 bold', command= cancel,
                   width=10, height=1, bg='red', fg='white').pack()
    
    
    globals().update(locals())
    screen2.mainloop()
#----------------------------------------------------------------

def page3():
    pg= 3
    global screen3
    screen3= create()
    
    def back():
        screen3.destroy()
        page2()
        
    back= Button(screen3, text= '<<', font='Arial 15 bold', command= back,
                 bg= 'black', fg= 'white').place(x= 20, y=20)

    
    if option=='deposit':
        dep_label= Label(screen3, text="DEPOSIT", font= 'Times 24 bold', bg='#6280b6')
        dep_label.pack(pady= 50)
        frame= Frame(screen3, bg='#6280b6', width=500, height=600)
        _100= Button(frame, text= "$100", font='Calibri 20 bold', width=14, height=2, command= amount_100).place(x=10, y=0)
        _500= Button(frame, text= "$500", font='Calibri 20 bold', width=14, height=2, command= amount_500).place(x=300, y=0)
        _1000= Button(frame, text= "$1000", font='Calibri 20 bold', width=14, height=2, command= amount_1000).place(x=10, y=150)
        _2000= Button(frame, text= "$2000", font='Calibri 20 bold', width=14, height=2, command= amount_2000).place(x=300, y=150)
        _5000= Button(frame, text= "$5000", font='Calibri 20 bold', width=14, height=2, command= amount_5000).place(x= 10, y=300)
        custom= Button(frame, text= "Custom", font='Calibri 20 bold', width=14, height=2, command= amount_custom).place(x=300, y=300)
        frame.pack()


    elif option=='withdraw':
        with_label= Label(screen3, text="WITHDRAW", font= 'Times 24 bold', bg='#6280b6')
        with_label.pack(pady= 50)
        frame= Frame(screen3, bg='#6280b6', width=500, height=600)
        _100= Button(frame, text= "$100", font='Calibri 20 bold', width=14, height=2,
                     command= amount_100).place(x=10, y=0)
        _500= Button(frame, text= "$500", font='Calibri 20 bold', width=14, height=2,
                     command= amount_500).place(x=300, y=0)
        _1000= Button(frame, text= "$1000", font='Calibri 20 bold', width=14, height=2,
                      command= amount_1000).place(x=10, y=150)
        _2000= Button(frame, text= "$2000", font='Calibri 20 bold', width=14, height=2,
                      command= amount_2000).place(x=300, y=150)
        _5000= Button(frame, text= "$5000", font='Calibri 20 bold', width=14, height=2,
                      command= amount_5000).place(x= 10, y=300)
        custom= Button(frame, text= "Custom", font='Calibri 20 bold', width=14, height=2,
                       command= amount_custom).place(x=300, y=300)
        frame.pack()

        
    elif option=='transfer':
        tran_label= Label(screen3, text="TRANSFER", font= 'Times 24 bold', bg='#6280b6')
        tran_label.pack(pady= 50)

        frame= Frame(screen3, bg='#6280b6', width=900,height=600)
        label1= Label(frame, text= "ID of person to transfer the amount to :", bg='#6280b6',
                      font='Calibri 17 bold', width=40, height=2).place(x=20, y=20)
        _transfer_id= Entry(frame, width=30, font= 'Calibri 15')
        _transfer_id.place(x=500, y=40)
        label2= Label(frame, text= "Amount to Transfer :", bg='#6280b6',
                      font='Calibri 17 bold', width=20, height=2).place(x=220, y=150)
        _transfer_amount= Entry(frame, width=30, font= 'Calibri 15')
        _transfer_amount.place(x=500, y=170)
        
        _enter_button= Button(frame, text= "Transfer", font='Calibri 17 bold', width=8, height=1,
                              command=tran_process).place(x=420, y=250)
        frame.pack()

    globals().update(locals())
    screen3.mainloop()

#----------------------------------------------------------------

def page4():
    pg= 4
    global screen4
    screen4= create()
    
    def ok():
        screen4.destroy()
        page1()
        
    start= "--------------------------------------------------\n" + f"Mr./Ms. {abc_name},\n"
    end= f" Your current balance is {user_list[2]}" + "\n--------------------------------------------------"
    if option=='withdraw':
        end_text= start + f"You have succesfully withdrawn ${x}." + end
    elif option=='deposit':
        end_text= start + f"You have succesfully deposited ${x}." + end
    elif option=='transfer':
        end_text= start + f"You have succesfully transferred {x} amount to {abc_name2} (ID:{abc_id2}).\n" + end
        
    succesful= Label(screen4, text= end_text, bg='#6280b6', font='helvetica 24').pack(pady= 100)
    thankyou= Label(screen4, text="--- Thank You For Using Python Bank ---",
                    bg='#6280b6', font='helvetica 30 bold').pack(pady= 10)
    okbutton= Button(screen4, text= 'OK', font='helvetica 20 bold',
                     bg= 'black', fg= 'white', command=ok).pack(pady= 40)

    globals().update(locals())
    screen4.mainloop()


####======================================== MAIN =======================================####
pg= 1
confirm= 'no'
while True:
    if confirm=='yes':
        break
    elif confirm=='no':
        if pg==1:
            page1()
        elif pg==2:
            page2()
        elif pg==3:
            page3()
        elif pg==4:
            page4()
    confirm= messagebox.askquestion("CONFIRM", "   Are you sure you want to exit the bank?  ")

    

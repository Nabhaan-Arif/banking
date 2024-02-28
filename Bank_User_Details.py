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
zer0= bank('','',0)
person1= bank('John', 1234, 11900)
person2= bank('Mark', 4321, 10400)
person3= bank('Ethan', 9876, 24900)
person4= bank('Arman', 2505, 14999)
person5= bank('Nabhaan', 1212, 901000)
person6= bank('Zaki', 2005, 25100)
person7= bank('Hareer', 6969, 6009)
person8= bank('Munaf', 9966, 9866)
person9= bank('Muhsin', 6847, 0)
person10= bank('Jusair', 9090, 1820)
person11= bank('Risfan', 1735, 90000)
person12= bank('Zanhar', 4444, 10000)
details= [zer0, person1, person2, person3, person4, person5, person6, person7, person8, person9, person10, person11, person12]

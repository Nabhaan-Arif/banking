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

person1= bank("John", 1234, 10000)
person2= bank("Mark", 4321, 20000)
person3= bank("Ethan", 9876, 15000)
person4= bank("Arman", 2505, 100)
person5= bank("Nabhaan", 1212, 900000)

details= [person1, person2, person3, person4, person5]

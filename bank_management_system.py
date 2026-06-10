class Bank: # creation of a class using class keyword 
    Branch = "State Bank of India " # class member 1
    IFSC = 25548679520012  # class member 2
    location = "Karloti" # class member 3

    def __init__(self,name,age,acc_no,balance):  # constructor 
       self.name = name #the self argument takes the address of the object 
       self.age = age
       self.acc_no = acc_no
       self.balance = balance
       self.transaction = []


    def deposit(self,dep_money):
       if dep_money>0:
         print("You deposited :",dep_money)
         self.balance += dep_money
         print("---Deposit completed---")
         print("Your bank balance :",self.balance)

         self.transaction.append(f"amount deposited:{dep_money}")
       else:
          print("invalid amount....")


    def withdraw(self,amount):
       if self.balance>=amount:
          self.balance-=amount
          print("---Withdrawl complete---")

          self.transaction.append(f"amount withdrawl :{amount}")
       else:
          print("Invalid withdrawl amount...")      


    def transfer(self,too_acc,amount):
       if too_acc>=amount:
          self.balance-=amount
          too_acc+=amount
          print("---Transfer successful---")
          self.transaction.append(f"amount transferred :{amount}")
          print(f"Second account Balance ={too_acc}")

          


    def check_bal(self):
       print(f"Your account number :{self.acc_no} ")
       print(f"Your Bank balance : {self.balance}")
   
   
    def transactions(self):
       print(self.transaction)


c1 = Bank("Shivanshu Sharma",19,784541196,50000)
c2 = Bank("Akshit ", 18,12774589, 7000)
c3 = Bank("Karan ",20,9901250578, 20000)





def choices():
     while True:
       print("--choose your choice below--")
       print("1 for deposit")
       print("2 for withdraw ")
       print("3 for transfer")
       print("4 to Check Balance ")
       print("5 to see transactions ")


       choice = int(input("enter your choice "))
      
       if choice == 1:
         dep_money = int(input("Enter amount to deposit :"))
         c1.deposit(dep_money)

       elif choice == 2:
         w_amount = int(input("Enter withdrawl amount : "))
         c1.withdraw(w_amount)

       elif choice == 3:
         t_amount = int(input("Enter amount to transfer : "))
         too_amount = int(input("Enter 2nd account balance : "))
         c1.transfer(too_amount,t_amount)

       elif choice == 4:
         c1.check_bal()

       elif choice == 5:
         c1.transactions()
    
choices()
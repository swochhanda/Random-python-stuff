''' Methods-Functions that are written inside a class 
  example: mylist=[1,2,3,4]
    len(mylist)->Function
    mylist.append(3)->Method '''


class Atm:
  def __init__(self,pin,balance:int):
        self.pin=pin
        self.balance=balance
        self.menu()
 
  def menu(self):
        while(True):
          user_input=int(input("""
          *********************************
          Hello, How would you like to continue?
          1.Enter 1 to create Pin
          2.Enter 2 to deposit
          3.Enter 3 to withdraw
          4.Enter 4 to Check Balance
          5.Enter 5 to Exit
          Enter your Choice:"""))
          if user_input==1:
              self.create_pin()
          elif user_input==2:
              self.deposit_balance()
          elif user_input==3:
              self.withdraw_balance()
          elif user_input==4:
              self.check_balance()
          elif user_input==5:
              break
          else:
              print("Invalid Input")

#To check whether the pin entered is correct or not
  def check_pin(self,temp):
      return temp==self.pin


  def create_pin(self):
        self.pin=input("Enter your Pin:")
        print("Pin Set Successfully")
    
  def check_balance(self):
        temp=input("Enter your pin:")
        if self.check_pin(temp):
          print(f"Your current balance is {self.balance}")
        else:
             print("Incorrect pin")

  def deposit_balance(self):
        temp=input("Enter your pin:")
        response=self.check_pin(temp)
        if response==True:
          amount=int(input("Enter the amount you want to deposit:"))
          if amount>0:
                self.balance+=amount
                print("Deposit sucessfully")
          else:
                print("The amount is not valid")
        elif response==False:
             print("Incorrect pin")

  def withdraw_balance(self):
        temp=input("Enter your pin:")
        response=self.check_pin(temp)
        if response==True:
            amount=int(input("Enter the amount you want to withdraw:"))
            if amount>self.balance:
                  print("Insuffecient amount")
            else:
                  self.balance=self.balance-amount
                  print(f"{amount} Withdrawn successfully")
        elif response==False:
             print("Incorrect pin")
atm=Atm(balance=10000,pin='0000')
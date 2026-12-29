
import json
import os

atm_pin=1213
balance=10000
count=0
transactions=[]

if os.path.exists("atm_data.json"):
  with open("atm_data.json","r") as file:
    data=json.load(file)
    balance=data["balance"]
    transactions=data["transactions"]

while count<3:
  pin=int(input("Enter your ATM pin: "))

  if pin==atm_pin:
    print("LOGIN SUCCESSFULLY")

    while True:
      print("\nOPTION 1 - Check Balance")
      print("OPTION 2 - Deposit Money")
      print("OPTION 3 - Withdraw Money")
      print("OPTION 4 - Exit")
      print("OPTION 5 - Transaction History")

      choice=int(input("Enter your option: "))

      if choice==1:
        print("Your Available balance is:",balance)

      elif choice==2:
        d=int(input("Enter deposit amount:"))

        if d>0:
          balance+=d
          transactions.append("Deposited: "+str(d))
          print("Deposit Successful!")
          print("Deposited Amount:",d)
          print("Total Balance:",balance)
        else:
          print("Invalid deposit amount")

      elif choice==3:
        w=int(input("Enter withdrawal amount:"))

        if w<=0:
          print("Invalid withdrawal amount")

        elif w>20000:
          print("Maximum withdrawal limit is 20000")

        elif w<=balance:
          balance-=w
          transactions.append("Withdrawn: "+str(w))
          print("Withdrawal Successful!")
          print("Withdrawn Amount:",w)
          print("Total Balance:",balance)

        else:
          print("Insufficient balance")

      elif choice==4:
        print("You are exited from the menu")
        print("THANK YOU")
        print("Have a nice day")
        break

      elif choice==5:
        print("\nTRANSACTION HISTORY")

        if len(transactions)==0:
          print("No transactions available")
        else:
          for i in transactions:
            print(i)

      else:
        print("Invalid Option")

    with open("atm_data.json","w") as file:
      json.dump({
        "balance":balance,
        "transactions":transactions
      },file)

    break

  else:
    count+=1
    print("Invalid Pin")
    print(3-count,"attempts remaining")

    if count==3:
      print("Your account has been locked. Please contact your bank.")

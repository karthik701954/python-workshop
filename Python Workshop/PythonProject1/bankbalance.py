balance=10000
amount=int(input("enter your amount"))
if(amount>balance):
    print("you have a insufficiant balance")
else:
    print("your amount has been debited")
    balance-=amount
    print(f"your new balance{balance}")


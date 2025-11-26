balance=10000
while True:
    type=input("enter the type credit/debit/stop:")
    if(type=="stop"):
        break
    elif(type=="credit"):
        credit_amount=int(input("enter the credit amount:"))
        balance=balance+credit_amount;
        print(f"the current balance is{balance}")
    elif(type=="credit"):
        debit_amount=int(input("enter the debit amount:"))
        if(balance<debit_amount):
            balance=balance-debit_amount
            print(f"amount debited and the current balance is{balance}")
        else:
            print("you have a insuficiant balance")
    else:
        print(f"balance:{balance}")
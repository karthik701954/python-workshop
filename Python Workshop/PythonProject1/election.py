Age=int(input("enter your age"))
def vote(Age):
    if(Age>18):
        print("eligible to vote")
    elif(Age<18):
        print("not eligible to vote")
vote(Age)


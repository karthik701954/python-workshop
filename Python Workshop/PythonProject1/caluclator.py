from nltk import choose


def userInput():
    first_input=int(input("enter the first number  :"))
    second_input=int(input("enter the second number  :"))
    return first_input,second_input

def add(a=0,b=0):
    return a+b
def sub(a=0,b=0):
    return a-b
def multi(a=0,b=0):
    return a*b
def div(a=0,b=0):
    return a/b
def madulas(a=0,b=0):
    return a%b

print("welcome to caluclator")
while True:
    print("select the choose :\n 1:add \n 2:sub \n 3:multi \n 4:div \n 5:modulas \n 6:stop")
    choose=int(input("enter the choice :"))

    if(choose==1):
        x,y=userInput()
        add(x,y)
        print(f"addition of two number:{add(x,y)}")
        break
    elif(choose==2):
        x,y = userInput()
        print(f"substraction of two number:{sub(x,y)}")
        break
    elif(choose==3):
        x,y = userInput()
        print(f"multiplication of two number:{multi(x,y)}")
        break
    elif(choose==4):
        x,y = userInput()
        print(f"division of two number:{div(x,y)}")
        break
    elif(choose==5):
        x,y = userInput()
        print(f"madulas of two number:{madulas(x,y)}")
        break
    elif(choose==6):
        print("thank you for using caluclator")
        break
    else:
        print("invalid choice")


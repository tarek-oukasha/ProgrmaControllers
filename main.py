# create a variable called as num ask the user to enter the number and then check if the number is positive negative or zero
while True :

    num = int(input("enter a number"))

    if num > 0 :
        print("the numebr you entered is positive")
    elif num < 0 :
        print("the number you entered is negative")
    else :
        print("the number you entered is zero")
    ans = input("do you want to continue")
    if ans == "yes" :
        continue
    else :
        break
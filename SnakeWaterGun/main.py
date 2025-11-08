#Snake  Water Gun Game

import random

computer = random.choice([-1,0,1])
youStr = input("Enter Your Choice: ")
youDict = {"s":-1, "w":0, "g":1}
reverseDict = {-1:"Snake", 0:"Water", 1:"Gun"}

you = youDict[youStr]

print(f"You chose {reverseDict[you]}")
print(f"Computer chose {reverseDict[computer]}")

if(computer == you):
    print("Draw")

else:
    if(computer == -1 and you == 0):
        print("You Win")
    elif(computer == -1 and you == 1):
        print("You Lose")
    elif(computer == 0 and you == -1):
        print("You Lose")
    elif(computer == 0 and you == 1):
        print("You Win")
    elif(computer == 1 and you == -1):
        print("You Win")
    elif(computer == 1 and you == 0):
        print("You Lose")
    else:
        print("Invalid Input")
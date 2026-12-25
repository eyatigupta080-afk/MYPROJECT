import random
a=random.randint(1,100)
b=int(input("guess a number between 1 and 100(both inclusive):"))
while(a!=b):
    if(a>b):
        print("guess a larger number")
        b=int(input("guess a number between 1 and 100(both inclusive):"))

    elif(a<b):
        print("guess a smaller number")
        b=int(input("guess a number between 1 and 100(both inclusive):"))

    else:
        break
print("you guessed correct")
print("----GAME OVER----")
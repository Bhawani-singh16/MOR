import random

number = random.randint(1,100)

attempts = 0
print("Welcome to the game")
print("guess the number between 1 to 100")         # (GUESS THE CORRECT NUMBER GAME)

while True:
    guess = int(input("Enter a number :"))
    attempts +=1

    if(guess>number):
        print("The number is lesser , Try again..")
    elif(guess<number):
        print("The number is higher , Try again.. ")
    else:
        print("congratulation ! You win the game..")
        break
print(f"{attempts}")


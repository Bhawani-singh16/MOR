import random
me = int(input("Enter a number:"))
computer =random.choice(1,2,3)
def kill(me , computer):                 #    ( IF YOU LOSE, YOU GOT KILLED GAME)
    if(me == computer):
        print("The got Killed by the computer,,,")
    else:
        print("You are safe ,, Welcome to next round...")
        print("hello world")
kill()      
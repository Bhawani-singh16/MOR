import random

computer = random.choice([-1 ,1, 0])                 
youstr= input("Enter user chioce :(s),(p),(r):___") 
youDict = {"p":1 , "r": -1, "s":0}
reverseDict = {1 : "paper", -1 : "rock", 0 :"scissors"}    #   (ROCK , PAPER , SCISSORS GAME.....)
user = youDict[youstr]

print(f"You choice is {youDict[youstr]} \nComputer choice is {reverseDict[computer]}")

if(computer == user):
    print("it's a draw")
else:    
   if(computer ==-1 and user ==1):
    print("User win!")

   elif(computer ==1 and user ==-1):
    print(" The computer win !")

   elif(computer ==-1 and user ==0):
    print("The computer win !")

   elif(computer ==0 and user ==-1):
    print("User win ! ")

   elif(computer ==0 and user ==1):
    print(" The computer win !")

   elif(computer ==1 and user ==0):
    print("User win ! ")

   else:
    print("something went wrong")




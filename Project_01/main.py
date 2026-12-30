'''
1 for snake
-1 for water 
0 for gun
'''

from _typeshed import ProfileFunction
computer = -1
you_str = input("Enter your choice: ")  # took input from the user
youDict = {"s": 1, "w": -1, "g": 0}
you = youDict[you_str] # converted the input taken

if(computer ==-1 and you == 1):
    print("You win!")

elif(computer ==-1 and you ==0):
    print("You Lose!")

if(computer ==0 and you ==-1):
    print("You win!")

elif(computer ==0 and you ==1):
    print("You Lose!")

if(computer ==1 and you ==0):
    print("You win!")

elif(computer ==1 and you ==-1):
    print("You Lose!")

else:
    print("Something went wrong!")

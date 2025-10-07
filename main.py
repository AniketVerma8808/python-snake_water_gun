"""
Snake Water Gun — console game
Rules:
- Snake beats Water (snake drinks water)
- Water beats Gun   (water damages gun)
- Gun beats Snake   (gun kills snake)
"""

import random

computer= random.choice([-1,0,1])
youstr= input("Enter your Choice:")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"Snake",-1:"Water",0:"Gun"}

if youstr not in youDict:
     print(" Invalid choice! Please enter s, w, or g.")
else:
    you= youDict[youstr]

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

if(computer==you):
    print("It's a tie")
# else:
#     if(computer==-1 and you==1):
#         print("You Win")
#     elif(computer==-1 and you ==0):
#         print("you Loss")
#     elif(computer==1 and you ==-1):
#         print("you Loss")
#     elif(computer==1 and you ==0):
#         print("you win")
#     elif(computer==0 and you ==-1):
#         print("you win")
#     elif(computer==0 and you ==0):
#         print("you Loss")
    
#     else:
#         print("Something went worng")

elif (computer == -1 and you == 1) or (computer==0 and you==-1)or(computer==1 and you==0):
    print("You win")
else:
    print("You Loss")
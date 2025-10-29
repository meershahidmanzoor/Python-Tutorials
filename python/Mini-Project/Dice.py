import random as random
print("THIS IS A  SIMPLE DICE GAME:->")
x="y"
while x=="y" or "Y": 
    x=input("Press Y to roll dice:->")
    number=random.randint(1,6)
    if number==1:
        print("------------")
        print("|          |")
        print("|          |")
        print("|     O    |")
        print("|          |")
        print("|          |")
        print("------------")
    if number==2:
        print("------------")
        print("|         O|")
        print("|          |")
        print("|          |")
        print("|          |")
        print("|O         |")
        print("------------")
      
    if number==3:
        print("------------")
        print("|         O|")
        print("|          |")
        print("|     O    |")
        print("|          |")
        print("|O         |")
        print("------------")
    if number==4:
        print("------------")
        print("|O        O|")
        print("|          |")
        print("|          |")
        print("|          |")
        print("|O        O|")
        print("------------")
    if number==5:
        print("------------")
        print("|     O    |")
        print("|          |")
        print("|O        O|")
        print("|          |")
        print("|O        O|")
        print("------------")
    if number==6:
        print("------------")
        print("|O        O|")
        print("|          |")
        print("|O        O|")
        print("|          |")
        print("|O        O|")
        print("------------")
       

import random


rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_img= [rock,paper,scissors]
num=random.randint(0,2)
ask=int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.2 \n"))
print("You choose:\n")
print(game_img[ask])
print("Computer Choose:\n")
print(game_img[num])

if num==0 and ask==2:
    print("Computer Wins!\n")
elif num==0 and ask==1:
    print("You Won!\n")
elif num>ask:
    print("Computer Wins\n")
elif num==ask:
    print("DRAW\n")
elif num<ask:
    print("You Won! \n")
else:
    print("Invalid Number, Please Try again.")





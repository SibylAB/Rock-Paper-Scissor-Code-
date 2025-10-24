import random

options = ("rock", "paper", "scissor")
Player = 'Anon'
Computer = random.choice(options)

Player = input("Enter a choice (rock, paper, scissor):")

if Player == Computer:
    print('Tie!')

elif (Player == 'rock' and Computer =='scissors') or\
     (Player == 'scissor' and Computer == 'paper') or\
     (Player == 'paper' and Computer == 'rock'):
 print('Win!')

else:
    print('Lose!')


    
    
                

print(f"Player: {Player}")
print(f"Computer: {Computer}")    


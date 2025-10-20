import random

user = input('Enter rock, paper, or scissors: ')
list = ['rock','paper','scissors']
computer = random.choice(list)

print(f'USER CHOOSE: {user}')
print(f'COMPUTER CHOOSE: {computer}')

if user == computer:
    print('Tie!')
elif user == 'rock':
    if computer == 'scissors':
        print('You win!')
    else:
        print('You lose!')
elif user == 'paper':
    if computer == 'rock':
        print('You win!')
    else:
        print('You lose!')
elif user == 'scissors':
    if computer == 'paper':
        print('You win!')
    else:
        print('You lose!')
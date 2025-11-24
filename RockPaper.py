import random
from enum import Enum

def get_choices():
    player_choice= input("Enter your choice:")
    options= ['rock','paper','scissors']
    computer_choice= random.choice(options)
    choices= {"player":player_choice,"computer":computer_choice}
    return choices


def check_win(player,computer):
    # print('You choose '+player+' Computer choose '+computer) 
    print(f'You choose {player} and computer choose {computer}')
    if player==computer:
        return "Its a tie !"
    elif player=="rock" and computer=="scissors":
        return "Rock smashes the scissor.You Win !"
    elif player == "scissors" and computer == "paper":
        return "Scissors cuts paper.You win !"
    else:
        return "You lose***"


# choices=get_choices()


# result=check_win(choices["player"],choices["computer"])
# print(result)

print(2|2)
print(round(3.3456789,4))
print(abs(-7.1))


class Status(Enum):
    SUCCESS = 1
    ERROR = 2

status=1

if status == Status.SUCCESS.value:
    print("SUCCESS")


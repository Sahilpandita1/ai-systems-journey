import random

choices = ["rock", "paper", "scissors"]
keep_playing = True
winning_count = {"player_one_winning":0, "player_two_winning":0}

while keep_playing:

    player_one = random.choice(choices)
    while True:
        player_two = input("Please enter your choice {rock , paper or scissors}: ").lower()
        if player_two in choices:
            break
        else:
            print("Please enter a valid input.")

    print(f"Player one chose: {player_one}")
    print(f"Player two chose: {player_two}")
    print()

    if player_one == player_two:
        print("It is a Tie!! Play Again ")
    elif ( player_one == 'rock' and player_two =='scissors' or player_one == 'paper' and player_two =='rock'
            or player_one == 'scissors' and player_two == 'paper'):
        print("Player one has won!!!!")
        print()

        winning_count["player_one_winning"] +=1
    else:
        print("Player two is the winner!!")
        print()
        winning_count["player_two_winning"] +=1

    another_round = input("Do you want to keep on Playing ? (Yes/No) ").lower()
    print()
    if another_round == 'no':
        keep_playing = False


print("--------Total Winning Count-----------")
for key,value in winning_count.items():
    print()
    print(f"{key:10} : {value}")
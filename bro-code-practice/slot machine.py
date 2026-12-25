import random
choices = ["🍒", "🍋", "🍊", "🔔", "⭐"]


def main():
    is_playing = True
    balance = 100

    print("*********************************")
    print("Welcome to Python SLot Machine!!!")
    print(choices)
    print("*********************************")

    print(f"Current Balance: ",balance)

    while is_playing:

        while True:
            amount = int(input("Place your bet amount: "))
            if amount > balance:
                print("Not enough Balance!! Amount should be lower than balance. ")
            elif amount <= 0:
                print("Amount can't be a negative number or zero! ")
            else:
                print("****Spinning*****")
                break

        balance = balance - amount ## Deduct the bet amount

        choice1 = random.choice(choices)
        choice2 = random.choice(choices)
        choice3 = random.choice(choices)

        print("*************************")
        print(choice1," | ",choice2," | ",choice3)
        print("*************************")

        if choice1 == choice2 == choice3 :
            print("***************************************")
            print("Congrats!!! You have hit the jackpot !!")
            print("***************************************")
            balance = balance + ( 3 * amount )
        elif(choice1 == choice2 or choice1==choice3 or choice2==choice3):
            print("You have won this round!!")
            balance = balance + (2 * amount)
        else:
            print("Sorry you have lost this round!!")

        play = input("Do you want to play again ? (Y/N): ")
        if play.lower()=='y':
            is_playing = True
        else:
            is_playing = False

        print(f"Your final winnings are:",balance)

if __name__ == '__main__':
    main()
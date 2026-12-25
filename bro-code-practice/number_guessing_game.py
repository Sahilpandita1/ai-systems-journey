import random

low=1
high=100
actual_number = random.randint(low,high)

guess=0
guess_correctly=False

while guess < 5:
    user_guess=int(input("Please guess the number: "))

    if user_guess > high or user_guess < low:
        print(f"Please enter a number between {low} and {high}")
    else:
        guess += 1

        if user_guess == actual_number:
            print(f"Congrats!! , You have guessed correctly the actual number was {actual_number}")
            print(f"Total Number of guesses: {guess}")
            guess_correctly = True
            break
        elif user_guess > actual_number:
            print("The number you guessed is bigger than the actual number. Try again!! ")
        elif user_guess < actual_number:
            print("The number you guessed is lower than the actual number. Try again!! ")

if guess_correctly == False:
    print("Sorry! You have run out of guesses")
    print(f"The Actual Number was {actual_number}")





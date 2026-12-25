import random

words = ["python","computer","programming","developer","hangman","elephant","guitar","mountain",
         "diamond","airport","chocolate","rainbow","football","basketball","umbrella","sandwich","dinosaur",
         "library","calendar","adventure","telephone","internet","keyboard","puzzle","rocket","volcano",
         "island","penguin","sunflower"]

secret_word = random.choice(words)
secret_list = list(secret_word)
unique_secret_words = sorted(list(set(secret_list)))
number_of_guess = 6
guess_list = []
correct_guesses = []

while number_of_guess > 0:

    print("\n")
    for word in secret_list:
        if word in guess_list:

            print(word, end=" ")
        else:
            print("_", end=" ")
    print(f"\nRemaining lives: {number_of_guess}")

    while True:
        guess = input("Please guess a letter: ").lower()
        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a valid character")
        elif guess in guess_list:
            print("This alphabet is already guessed!")
        else:
            guess_list.append(guess)
            break

    if guess not in unique_secret_words:
        number_of_guess = number_of_guess - 1
        if number_of_guess == 0:
            print(f"\nYou will be hanged man!! The word was: {secret_word}")
            break
        else:
            print("Wrong guess! You live to see another day!")

    elif guess in unique_secret_words:
        correct_guesses.append(guess)

        if sorted(correct_guesses) == sorted(unique_secret_words):
            print(f"\nYou have won!! The word was indeed: {secret_word}")
            break
        else:
            print("You've guessed right!")

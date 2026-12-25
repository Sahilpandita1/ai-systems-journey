questions = ("What is the only metal that is liquid at room temperature?",
             "Which ancient civilization built Machu Picchu?",
             "Which country has the most natural lakes in the world?",
             "Who wrote The Master and Margarita?",
             "Which planet rotates on its axis in the opposite direction to most planets in our Solar System?")

options = ((" A) Mercury , B) Gallium , C) Cesium , D) Bromine"),
           ("A) Aztec , B) Maya , C) Inca , D) Olmec"),
           ( "A) Russia , B) Canada ,C) Brazil , D) United States "),
           ( "A) Leo Tolstoy,B) Fyodor Dostoevsky,C) Mikhail Bulgakov,D) Anton Chekhov "),
           ( "A) Mars, B) Venus, C) Uranus, D) Neptune") )


answers = ( "A" , "C" , "B" , "C" , "B")
guesses = []
score = 0
questions_num=0



for question in questions:
    print("-----------------------")
    print(question, end = " ")
    print()
    for option in options[questions_num].split(","):
        print(option.strip())

    guess = input(f"Please enter your guess out of the 4 options: ").upper()
    guesses.append(guess)
    if guess == answers[questions_num]:
        print("CORRECT!!")
        score += 1
    else:
        print("INCORRECT!!")
        print(f"The actual correct answer is {answers[questions_num]}")

    questions_num = questions_num + 1

print("Guesses:", end = "")
for guess in guesses:
    print(guess, end = "")
print()

print("Answers:", end = " ")
for answer in answers:
    print(answer, end = " ")
print()


print("Your score is:", end = "")
print(f"{score}")


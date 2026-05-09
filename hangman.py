import random

words = ["Red", "Blue", "Green", "Yellow", "orange"]

word = random.choice(words)
guessed = []
wrong = 0

while wrong < 3:
    display = ""
    for letter in word:
        if letter in guessed:
            display = display + letter + " "
        else:
            display = display + "_ "

    print("-------Welcome to Hangman!Game-------")
    print("Chance to guesses left:", 3 - wrong)
    print("Guessed letters:", guessed)

    if "_" not in display:
        print("You won! The word was:", word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed:
        print("You guessed that letter already! Try different letter.")
    elif guess in word:
        guessed.append(guess)
        print("Correct!")
    else:
        guessed.append(guess)
        wrong = wrong + 1
        print("Wrong! guess Try again")

if wrong == 3:
    print("\nGame over! The word was:" + word)
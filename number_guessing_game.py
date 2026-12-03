import random

highScore = 0
playAgain = "yes"

while playAgain == "yes":
    secretNumber = random.randint(1, 100)
    guessCount = 0
    guessedCorrectly = False

    print("I'm thinking of a number between 1 and 100")

    while guessedCorrectly == False:
        text = input("Enter your guess: ")
        if not text.isdecimal():
            print("Please enter a whole number")
            continue
        guess = int(text)
        guessCount = guessCount + 1

        if guess > secretNumber:
            print("Too high")
        elif guess < secretNumber:
            print("Too low")
        else:
            print("Correct")
            guessedCorrectly = True

    print("It took you", guessCount, "guesses")

    if highScore == 0:
        highScore = guessCount
    elif guessCount < highScore:
        highScore = guessCount
        print("You beat your previous high score!")

    print("High score:", highScore)

    playAgain = input("Do you want to play again? (yes/no): ").lower()

print("Thanks for playing!")

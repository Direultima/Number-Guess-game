import random

number = random.randint(1, 100)
attempts = 0
attemptsLeft = 7

while True:
    guess = int(input("Guess a number between 1 and 100: "))
    attempts += 1
    attemptsLeft -=1

    if guess < number:
        print("Too low, you have {attemptsLeft} )
    elif guess > number:
        print("Too high")
    else:
        print(f"You got it in {attempts} guesses!")
        break
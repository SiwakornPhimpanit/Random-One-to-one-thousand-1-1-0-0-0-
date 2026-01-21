import random

number = random.randint(1, 1000)
max_round = 11

print("I am thinking of a number between 1 and 1000")

for round in range(1, max_round + 1):
    print(f"Take a guess, round {round}")
    guess = int(input("Enter number: "))

    if guess < number:
        print("Your guess is too low.")
    elif guess > number:
        print("Your guess is too high.")
    else:
        print(f"Good job! You guessed my number in {round} guesses!")
        break
else:
    print(f"Sorry, you did not guess the number. The number was {number}.")

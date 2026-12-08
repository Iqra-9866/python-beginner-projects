secret = 7
guess = 0
attempts = 0

while guess != secret and attempts < 5:

    guess = int(input("Guess the number: "))
    attempts = attempts + 1

    if guess > secret:
        print("Too high!")

    elif guess < secret:
        print("Too low!")

    else:
        print("Congratulations! You won!")

if guess != secret:
    print("Game Over! You have used all 5 attempts.")

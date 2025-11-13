import random

print("I'm thinking of a number between 1 and 20...")
secret = random.randint(1, 20)

while True:
    guess = input("Take a guess (or type 'q' to quit): ")

    if guess.lower() == "q":
        print(f"Okay, bye! The number was {secret}.")
        break

    if not guess.isdigit():
        print("Please enter a number!")
        continue

    guess = int(guess)

    if guess < secret:
        print("Too low! 📉")
    elif guess > secret:
        print("Too high! 📈")
    else:
        print("You got it! 🎉")
        break

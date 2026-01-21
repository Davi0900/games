import random

print("🎯 Welcome to the Guessing Game!")
print("I'm thinking of a number between 1 and 10.")

secret_number = random.randint(1, 10)
attempts = 0

while True:
    guess = input("Take a guess (or type 'q' to quit): ")

    if guess.lower() == 'q':
        print("Game over. The number was:", secret_number)
        break

    guess = int(guess)
    attempts += 1

    if guess < secret_number:
        print("Too low! 📉")
    elif guess > secret_number:
        print("Too high! 📈")
    else:
        print(f"🎉 Correct! You guessed it in {attempts} tries.")
        break

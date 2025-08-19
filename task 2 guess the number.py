import random
def guess_the_number():
    print("🎯 Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100.")
    print("Try to guess it!")

    # Step 1: Generate a random number
    number_to_guess = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            # Step 2: Take user input
            guess = int(input("Enter your guess (1-100): "))
            attempts += 1

            # Step 3: Compare guess with random number
            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"🎉 Correct! You guessed the number in {attempts} attempts.")
                break
        except ValueError:
            print("⚠️ Please enter a valid number.")

# Run the game
if __name__ == "__main__":
    guess_the_number()

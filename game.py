import random

def number_guessing_game():
    secret_number = random.randint(1, 100) 
    attempts = 0
    guessed_correctly = False

    print("Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100. Can you guess it?")

    while not guessed_correctly:
        guess_input = input("Enter your guess: ")

        while not guess_input.isnumeric():
            print("Invalid input. Please enter a whole number.")
            guess_input = input("Enter your guess: ")

        guess = int(guess_input)
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed the number", secret_number ,"in" , attempts, "attempts.")
            guessed_correctly = True

number_guessing_game()
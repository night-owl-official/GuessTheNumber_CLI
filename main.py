import random
from art import logo


if __name__ == "__main__":

    game_running = True

    while game_running:
        print(logo)
        print("Welcome to the Number Guessing Game!")

        random_number = random.randint(1, 100)
        print("I'm thinking of a number between 1 and 100.")

        difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
        if difficulty == "easy":
            number_of_guesses = 10
        elif difficulty == "hard":
            number_of_guesses = 5
        else:
            number_of_guesses = 10

        number_guessed = False
        while not number_guessed and number_of_guesses > 0:
            print(f"You have {number_of_guesses} attempts to guess the number.")

            user_guess = input("Make your guess: ")

            if not user_guess.isdigit():
                print("That's not a number. Try again.\n")
                continue

            if int(user_guess) > random_number:
                print("Too high. Guess lower.")
            elif int(user_guess) < random_number:
                print("Too low. Guess higher.")
            else:
                number_guessed = True
                print(f"You got it! The number was {random_number}.")

            number_of_guesses -= 1
            if number_of_guesses == 0:
                print("Unfortunately, you didn't get it right, sorry.")
                print(f"The number was {random_number}.")

            print()

        user_choice = input("Would you like to play again? (y/n): ").lower()
        if user_choice == "n":
            print("\nGoodbye!")
            game_running = False
        else:
            print("\n" * 100)

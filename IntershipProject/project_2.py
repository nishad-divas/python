
import random

def number_guessing_game():

    print("===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)
    attempts = 0
    score = 100

    while True:

        try:
            guess = int(input("Guess a number between 1 and 100: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                attempts -= 1
                continue

            if guess == secret_number:
                print("\nCongratulations! You guessed correctly.")
                print("Secret Number:", secret_number)
                print("Total Attempts:", attempts)
                print("Your Score:", max(score, 0))
                break

            elif guess < secret_number:
                print("Too Low! Try a bigger number.")

            else:
                print("Too High! Try a smaller number.")

            score -= 10

        except ValueError:
            print("Invalid input! Enter a valid number.")

number_guessing_game()

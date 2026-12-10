
import random
import string
from collections import Counter

def number_guessing_game():

    best_score = 0

    while True:

        secret_number = random.randint(1, 100)
        attempts = 7
        score = 100
        guesses = 0

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100")
        print("You have 7 attempts.")

        while attempts > 0:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                guesses += 1
                attempts -= 1

                if guess == secret_number:
                    print("Correct! You guessed the number.")
                    print("Your score:", score)

                    if score > best_score:
                        best_score = score

                    break

                elif guess > secret_number:
                    print("Too high! Try a smaller number.")

                else:
                    print("Too low! Try a bigger number.")

                score -= 10

                print("Attempts remaining:", attempts)

            except ValueError:
                print("Invalid input! Enter a whole number.")

        else:
            print("\nGame over!")
            print("The secret number was:", secret_number)
            print("Your score:", score)

        print("Total valid guesses:", guesses)
        print("Best score:", best_score)

        replay = input("\nPlay again? (yes/no): ").lower()

        if replay != "yes":
            break

def word_counter():

    filename = "sample.txt"

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        text = text.lower()

        text = text.translate(
            str.maketrans("", "", string.punctuation)
        )

        words = text.split()

        word_counts = Counter(words)

        total_words = len(words)
        unique_words = len(word_counts)

        print("\n===== WORD COUNTER =====")

        print("Total words:", total_words)
        print("Unique words:", unique_words)

        print("\nTop 10 Most Common Words")
        print("------------------------------")
        print("Word              Count")
        print("------------------------------")

        for word, count in word_counts.most_common(10):
            print(f"{word:<18}{count}")

    except FileNotFoundError:
        print("Error: sample.txt file not found!")
        print("Please create sample.txt in the project folder.")

def main():

    while True:

        print("\n================================")
        print(" NUMBER GUESSING GAME & WORD COUNTER")
        print("================================")

        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("\nEnter your choice (1-3): ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("\nThank you for using the program!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")

if __name__ == "__main__":
    main()

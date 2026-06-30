import random

# Predefined list of words to choose from
WORDS = ["python", "hangman", "computer", "elephant", "keyboard","stick","electronics","computer"]

MAX_INCORRECT_GUESSES = 6


def choose_word(word_list):
    """Randomly pick a word from the list."""
    return random.choice(word_list)


def display_word(word, guessed_letters):
    """Show the word with unguessed letters as underscores."""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()


def play_hangman():
    word = choose_word(WORDS)
    guessed_letters = []
    incorrect_guesses = 0

    print("Welcome to Hangman!")
    print(f"You have {MAX_INCORRECT_GUESSES} incorrect guesses allowed.")
    print()

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        print("Word: " + display_word(word, guessed_letters))
        print(f"Incorrect guesses: {incorrect_guesses}/{MAX_INCORRECT_GUESSES}")
        if guessed_letters:
            print("Guessed letters: " + ", ".join(guessed_letters))
        print()

        # Check for win condition
        if all(letter in guessed_letters for letter in word):
            print("Congratulations! You guessed the word: " + word)
            break

        guess = input("Guess a letter: ").lower().strip()

        # Basic input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try again.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    else:
        # This runs if the while loop exits because incorrect_guesses reached the max
        print("You've run out of guesses! Game over.")
        print("The word was: " + word)


def main():
    play_again = "yes"
    while play_again == "yes":
        play_hangman()
        play_again = input("\nWould you like to play again? (yes/no): ").lower().strip()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()

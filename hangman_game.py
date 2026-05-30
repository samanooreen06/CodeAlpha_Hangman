import random
#  Word list
WORDS = ["games", "hangman", "typing", "programming", "challenge"]
HANGMAN_STAGES = [
    # 0 wrong guesses
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    # 1
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    # 2
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    # 3
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    # 4
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    # 5
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    # 6 – game over
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
""",
]

MAX_WRONG = 6


def display_board(wrong_guesses: int, guessed_letters: set, word: str) -> None:
    """Print the current gallows, masked word, and game stats."""
    print(HANGMAN_STAGES[wrong_guesses])

    # Masked word: show letter if guessed, underscore otherwise
    masked = " ".join(letter if letter in guessed_letters else "_" for letter in word)
    print(f"  Word : {masked}")
    print(f"  Wrong guesses left : {MAX_WRONG - wrong_guesses}")

    # Sort guessed letters for readability
    if guessed_letters:
        print(f"  Letters tried      : {', '.join(sorted(guessed_letters))}")
    print()


def get_player_guess(guessed_letters: set) -> str:
    """Prompt until the player enters a valid, not-yet-tried letter."""
    while True:
        guess = input("  Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("  ⚠  Please enter a single letter (a–z).")
        elif guess in guessed_letters:
            print(f"  ⚠  You already tried '{guess}'. Pick another.")
        else:
            return guess


def play_game() -> None:
    """Run one full game of Hangman."""
    word = random.choice(WORDS)
    guessed_letters: set = set()
    wrong_guesses = 0

    print("\n" + "=" * 40)
    print("        W E L C O M E  T O  H A N G M A N")
    print("=" * 40)
    print(f"  The secret word has {len(word)} letters. Good luck!\n")

    while wrong_guesses < MAX_WRONG:
        display_board(wrong_guesses, guessed_letters, word)

        # Check win condition
        if all(letter in guessed_letters for letter in word):
            print("   Congratulations!🎉 You guessed the word  :", word.upper())
            return

        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            occurrences = word.count(guess)
            print(f"\n  ✅  Nice! '{guess}' is in the word"
                  f" ({occurrences} time{'s' if occurrences > 1 else ''}).\n")
        else:
            wrong_guesses += 1
            remaining = MAX_WRONG - wrong_guesses
            print(f"\n  ❌  '{guess}' is not in the word."
                  f"  {remaining} wrong guess{'es' if remaining != 1 else ''} remaining.\n")

    # Final board showing full hangman
    display_board(wrong_guesses, guessed_letters, word)
    print("    Game over!💀  The word was:", word.upper())


def main() -> None:
    while True:
        play_game()
        print()
        again = input("  Play again? (y/n): ").strip().lower()
        if again != "y":
            print("\n  Thanks for playing! Goodbye. 👋\n")
            break


if __name__ == "__main__":
    main()

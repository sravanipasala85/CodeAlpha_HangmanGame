import random

# 1. List of 5 predefined words
words = ["python", "laptop", "network", "keyboard", "internet"]

# 2. Pick a random word
secret_word = random.choice(words)

# 3. Setup
guessed_letters = []          # letters the player has already tried
display = ["_"] * len(secret_word)   # shows progress, e.g. _ y _ _ _ _
max_wrong = 6                 # limit for incorrect guesses
wrong_guesses = 0

print("=== HANGMAN GAME ===")
print("Guess the word one letter at a time. You have 6 wrong guesses.\n")

# 4. Main game loop
while wrong_guesses < max_wrong and "_" in display:
    print("Word:", " ".join(display))
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Guessed so far:", ", ".join(guessed_letters))

    guess = input("Enter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check the guess
    if guess in secret_word:
        print("Good guess!\n")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
    else:
        wrong_guesses += 1
        print("Wrong guess!\n")

# 5. Result
if "_" not in display:
    print("Word:", " ".join(display))
    print("Congratulations! You won!")
else:
    print("Game over! The word was:", secret_word)
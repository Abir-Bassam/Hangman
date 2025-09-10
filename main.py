import random

words = [
    "cat", "dog", "sun", "apple", "book", "tree", "fish", "ball", "car", "milk",   # سهلة للصغار
    "python", "programming", "computer", "hangman", "developer", "keyboard", "internet", "notebook", "algorithm", "variable",  # متوسطة
    "encyclopedia", "architecture", "microprocessor", "mathematics", "environment", "international", "communication", "university", "responsibility", "imagination"  # صعبة
]
word = random.choice(words)
word_letters = set(word)
guessed_letters = set()
attempts = 6

stages = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
"""
]

print("Welcome to Hangman!")

while len(word_letters) > 0 and attempts > 0:
    word_display = [letter if letter in guessed_letters else "_" for letter in word]
    print(stages[6 - attempts])
    print("Word: ", " ".join(word_display))
    print(f"Attempts left: {attempts}")
    print(f"Guessed letters: {' '.join(sorted(guessed_letters))}")

    guess = input("Guess a letter: ").lower()
    
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue
    
    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word_letters:
        guessed_letters.add(guess)
        word_letters.remove(guess)
        print(f"Good job! '{guess}' is in the word.")
    else:
        guessed_letters.add(guess)
        attempts -= 1
        print(f"Wrong! '{guess}' is not in the word.")

if attempts == 0:
    print(stages[6])
    print(f"You lost! The word was: {word}")
else:
    print(f"Congratulations! You guessed the word: {word}")

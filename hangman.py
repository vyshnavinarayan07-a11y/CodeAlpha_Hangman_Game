import random
words = ["python", "apple", "school", "computer", "coding"]
secret_word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6
print("==========================")
print("       HANGMAN GAME")
print("==========================")
while incorrect_guesses < max_attempts:
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word)
    print("Incorrect guesses left:", max_attempts - incorrect_guesses)
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        break
    guess = input("Guess a letter: ").strip().lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue
    guessed_letters.append(guess)
    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")
else:
    print("\nYou lost!")
    print("The secret word was:", secret_word)

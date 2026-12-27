import random
words = ["ameena", "ardra", "anagha", "ashtami", "gayathri"]
word = random.choice(words)
print("_ " * len(word))
guessed_letters = []
wrong_guesses = 0
while True:
    guess = input("Guess a letter: ").lower()
    guessed_letters.append(guess)
    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Wrong guesses:", wrong_guesses)
    for letter in word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    print()
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break   
    if wrong_guesses == 6:
        print("Game Over! The word was:", word)
        break
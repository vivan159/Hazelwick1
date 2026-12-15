import random

words = ["python", "school", "computer", "apple", "church",
         "water", "hot", "cold", "cool", "hello", "bye",
         "personification", "scapegoat","haleem","hateem","vivan","samuel","dheeraj","Uthmaan","muhammad","luis","iarslav","gupuran","ajin","agent","build","hangman"]

word = random.choice(words)

guessed = ""

lives = 6

while lives > 0:

    missing = 0

    for letter in word:

        if letter in guessed:
            print(letter, end=" ")

        else:
            print("_", end=" ")
            missing = missing + 1

    print()

    if missing == 0:
        print("You win!")
        break

    guess = input("Guess a letter or the word: ").lower()

    if guess == word:
        print("You win!")
        break

    if guess in guessed:
        print("You already guessed that letter!")

    else:
        guessed = guessed + guess

        if guess in word:
            print("Yes!")

        else:
            lives = lives - 1
            print("Wrong! Lives left:", lives)

if lives == 0:
    print("Game over!")
    print("The word was:", word)
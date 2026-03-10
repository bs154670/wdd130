import random

word_list = ["apple", "grape", "chair", "table", "plant", "stone", "light"]

secret_word = random.choice(word_list)
attempts = 6

print("🎯 Welcome to Python Wordle!")
print("Guess the 5-letter word. You have 6 tries.\n")

def check_guess(guess, secret):
    result = ["⬜"] * 5
    secret_copy = list(secret)

    for i in range(5):
        if guess[i] == secret[i]:
            result[i] = "🟩"
            secret_copy[i] = None

    for i in range(5):
        if result[i] == "⬜" and guess[i] in secret_copy:
            result[i] = "🟨"
            secret_copy[secret_copy.index(guess[i])] = None

    return "".join(result)

for attempt in range(attempts):
    guess = input(f"Attempt {attempt + 1}/6: ").lower()

    if len(guess) != 5:
        print("⚠ Please enter exactly 5 letters.\n")
        continue

    if guess not in word_list:
        print("⚠ Word not in word list.\n")
        continue

    feedback = check_guess(guess, secret_word)
    print("Result:", feedback, "\n")

    if guess == secret_word:
        print("🎉 Congratulations! You guessed the word!")
        break
else:
    print(f"💀 Game Over! The word was: {secret_word}")

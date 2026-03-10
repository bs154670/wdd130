# make wordle game
import random
def wordle():
    words = ["apple", "grape", "peach", "berry", "mango"]
    word = random.choice(words)
    attempts = 6
    print("Welcome to Wordle!")
    print("You have 6 attempts to guess the 5-letter word.")
    
    for attempt in range(attempts):
        guess = input(f"Attempt {attempt + 1}: ").lower()
        
        if len(guess) != 5:
            print("Please enter a 5-letter word.")
            continue
        
        if guess == word:
            print("Congratulations! You've guessed the word!")
            return
        
        feedback = []
        for i in range(5):
            if guess[i] == word[i]:
                feedback.append("G")  # Green for correct letter and position
            elif guess[i] in word:
                feedback.append("Y")  # Yellow for correct letter but wrong position
            else:
                feedback.append("B")  # Black for incorrect letter
        
        print("Feedback: " + "".join(feedback))
    
    print(f"Sorry, you've used all attempts. The word was '{word}'.")
wordle()

# make an adventure game

def adventure_game():
    print("Welcome to the adventure game!")
    print("You are in a dark forest. You see a path to the left and a path to the right.")
    choice = input("Which path do you choose? (left/right) ")
    
    if choice == "left":
        print("You walk down the left path and find a treasure chest!")
        print("Congratulations, you win!")
    elif choice == "right":
        print("You walk down the right path and encounter a monster!")
        print("What do you do? (fight/run) ")
        action = input("Choose your action: ")
        if action == "fight":
            print("You bravely fight the monster and win!")
            print("Congratulations, you win!")
        elif action == "run":
            print("You run away safely, but you miss out on the treasure.")
            print("Game over.")
    else:
        print("Invalid choice. Please choose 'left' or 'right'.")
        adventure_game()  # Restart the game if the input is invalid
adventure_game()
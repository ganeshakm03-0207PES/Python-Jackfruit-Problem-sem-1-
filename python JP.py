import random
from collections import Counter

# ------------------ DICE ROLL SIMULATION ------------------
def dice_roll_simulation():
    print("\n🎲 DICE ROLL SIMULATION 🎲")
    try:
        num_rolls = int(input("Enter number of rolls: "))
        num_sides = int(input("Enter number of sides on the dice: "))
    except ValueError:
        print("Invalid input! Returning to menu.")
        return

    if num_rolls <= 0 or num_sides <= 0:
        print("Please enter positive values!")
        return

    results = []
    for _ in range(num_rolls):
        roll = random.randint(1, num_sides)
        results.append(roll)

    roll_counts = Counter(results)

    print(f"\n--- Dice Roll Simulation ({num_rolls} Rolls, {num_sides}-sided Die) ---")
    print("Roll\tCount\tPercentage")
    print("-" * 40)

    for face in range(1, num_sides + 1):
        count = roll_counts.get(face, 0)
        percentage = (count / num_rolls) * 100
        print(f"{face}\t{count}\t{percentage:.2f}%")

    print("\n--- Visual Distribution ---")
    for face in range(1, num_sides + 1):
        count = roll_counts.get(face, 0)
        bar_length = int((count / num_rolls) * 50)
        print(f"{face}: {'#' * bar_length} ({count})")


# ------------------ NUMBER GUESSING GAME ------------------
def user_guess():
    print("\n🔢 NUMBER GUESSING GAME 🔢")
    number = random.randint(1, 100)
    attempts = 0

    print("Guess a number between 1 and 100 (type 'quit' to exit).")

    while True:
        guess = input("Enter your guess: ")

        if guess.lower() == "quit":
            print(f"Game ended. The number was {number}.")
            break

        try:
            guess = int(guess)
            attempts += 1

            if guess < number:
                print("Too low! 📉")
            elif guess > number:
                print("Too high! 📈")
            else:
                print(f"Correct! 🎉 You guessed it in {attempts} attempts.")
                break
        except ValueError:
            print("Enter a valid number!")


# ------------------ ROCK PAPER SCISSORS ------------------
def rock_paper_scissors():
    print("\n✊✋✌ ROCK - PAPER - SCISSORS ✊✋✌")
    print("Type 'exit' to quit.\n")

    choices = ["rock", "paper", "scissors"]
    player_score = 0
    computer_score = 0
    rounds = 0

    while True:
        user = input("Enter rock / paper / scissors: ").lower()

        if user == "exit":
            print("\n=== FINAL SCOREBOARD ===")
            print(f"Total Rounds: {rounds}")
            print(f"You: {player_score} | Computer: {computer_score}")
            break

        if user not in choices:
            print("Invalid choice! Try again.\n")
            continue

        computer = random.choice(choices)
        print("Computer chose:", computer)

        rounds += 1

        if user == computer:
            print("Result: Draw!")
        elif (user == "rock" and computer == "scissors") or \
             (user == "paper" and computer == "rock") or \
             (user == "scissors" and computer == "paper"):
            print("Result: You Win!")
            player_score += 1
        else:
            print("Result: Computer Wins!")
            computer_score += 1

        print(f"Score → You: {player_score} | Computer: {computer_score} | Round: {rounds}\n")


# ------------------ MAIN MENU ------------------
def main_menu():
    while True:
        print("\n==============================")
        print("   🎮 GAME MENU 🎮")
        print("==============================")
        print("1. Dice Roll Simulation")
        print("2. Number Guessing Game")
        print("3. Rock - Paper - Scissors")
        print("4. Exit")
        print("==============================")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            dice_roll_simulation()
        elif choice == "2":
            user_guess()
        elif choice == "3":
            rock_paper_scissors()
        elif choice == "4":
            print("Exiting the program... Goodbye! 👋")
            break
        else:
            print("Invalid choice! Enter 1–4.")


# Run the main menu
main_menu()

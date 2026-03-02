import random

def play_game():
    target_number = random.randint(1, 100)
    attempts = 0
    print("--- Welcome to the Numerical Logic Challenge ---")
    print("I am thinking of a number between 1 and 100.")

    while True:
        try:
            # COMMUNICATION: Clear user prompts
            user_guess = int(input("\nEnter your guess: "))
            attempts += 1

            # NUMERICAL LOGIC: Comparison operators
            if user_guess < target_number:
                print("Too low! Try a higher number.")
            elif user_guess > target_number:
                print("Too high! Try a lower number.")
            else:
                print(f"🎯 Correct! You found it in {attempts} attempts.")
                break
        
        except ValueError:
            # ERROR HANDLING: Proves you think about edge cases
            print("Invalid input. Please enter a whole number.")

if __name__ == "__main__":
    play_game()

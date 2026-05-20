import random  # Built-in module for the guessing game

def grade_calculator():
    """Tool 1: Calculates average grade and pass/fail status."""
    print("\n--- Grade Calculator ---")
    try:
        num_subjects = int(input("How many subjects do you have? "))
        if num_subjects <= 0:
            print("Please enter a number greater than 0.")
            return

        total_score = 0
        for i in range(1, num_subjects + 1):
            score = float(input(f"Enter score for subject {i} (0-100): "))
            total_score += score

        average = total_score / num_subjects
        print(f"Your average score is: {average:.2f}")

        # Using nested conditions and boolean expressions
        if average >= 50:
            if average >= 80:
                print("Status: Passed with Distinction!")
            else:
                print("Status: Passed!")
        else:
            print("Status: Failed. Please keep trying!")
    except ValueError:
        print("Invalid input. Please enter numbers only.")

def number_guessing_game():
    """Tool 2: A simple while-loop game using the random module."""
    print("\n--- Number Guessing Game ---")
    secret_number = random.randint(1, 20)
    attempts = 0
    max_attempts = 5

    print("I am thinking of a number between 1 and 20. You have 5 attempts to guess what number I'm thinking of!")

    while attempts < max_attempts:
        try:
            guess = int(input("Take a guess: "))
            attempts += 1

            if guess == secret_number:
                print(f"Congratulations! You guessed it in {attempts} attempts!")
                break
            elif guess < secret_number:
                print("Too low!")
            else:
                print("Too high!")
        except ValueError:
            print("Invalid input. Please enter an integer.")
    else:
        print(f"Game over! The correct number was {secret_number}.")

def even_odd_checker():
    """Tool 3: An Even or Odd checker that uses modulus and combined logical operators."""
    print("\n--- Even or Odd Checker ---")
    try:
        num = int(input("Enter an integer to check: "))
        
        if num % 2 == 0 and num > 0:
            print(f"{num} is a Positive Even number.")
        elif num % 2 != 0 and num > 0:
            print(f"{num} is a Positive Odd number.")
        elif num == 0:
            print("The number is Zero (Even).")
        else:
            # Using 'or' operator
            print(f"{num} is a Negative number and is either even or odd.")
    except ValueError:
        print("Invalid input. Please enter a whole number.")

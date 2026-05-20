# Importing our custom module (Helpers)
import Helpers 

def show_menu():
    """This displays the interactive user menu."""
    print("\n==============================")
    print("      PYTHON MINI-TOOLKIT     ")
    print("==============================")
    print("1. Grade Calculator")
    print("2. Number Guessing Game")
    print("3. Even or Odd Checker")
    print("4. Exit")
    print("==============================")

def main():
    """Main application loop which handles the users choice."""
    running = True
    
    while running:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == "1":
            Helpers.grade_calculator()
        elif choice == "2":
            Helpers.number_guessing_game()
        elif choice == "3":
            Helpers.even_odd_checker()
        elif choice == "4":
            print("\nThank you for using the Mini-Toolkit! Goodbye!")
            running = False  # Loop control to exit the program
        else:
            print("Invalid choice! Please select a valid option from 1 to 4.")

# Standard Python entry point to run the program
if __name__ == "__main__":
    main()

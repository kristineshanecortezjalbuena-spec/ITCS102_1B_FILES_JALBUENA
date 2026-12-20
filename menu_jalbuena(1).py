"""Python Fundamentals Learning  - Fundamentals of Computer Programming
Prepared by: Jalbuena, Kristine Shane C. | BSIT - 1B
"""

def pause():
    input("\nPress Enter to continue...")


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def show_print_examples():
    print("\n--- PRINT STATEMENTS ---")
    print("The print() function displays information on the screen.")
    print('\nExample: print("Hello, Python!")')
    print("Output:")
    print("Hello, Python!")
    message = input("\nEnter a message to display: ")
    print("Your message:", message)


def show_variable_examples():
    print("\n--- VARIABLES ---")
    print("A variable stores information that can be used later.")
    student_name = "Alex"
    age = 18
    print('\nExample: student_name = "Alex"; age = 18')
    print("Output:", student_name, age)
    name = input("\nEnter your name: ")
    user_age = input("Enter your age: ")
    print("Hello,", name + "!")
    print("You are", user_age, "years old.")


def show_operator_examples():
    print("\n--- OPERATORS ---")
    print("Arithmetic operators: +, -, *, /, //, %, **")
    first = get_number("Enter the first number: ")
    second = get_number("Enter the second number: ")
    print("Addition (+):", first + second)
    print("Subtraction (-):", first - second)
    print("Multiplication (*):", first * second)
    if second != 0:
        print("Division (/):", first / second)
        print("Floor division (//):", first // second)
        print("Modulo (%):", first % second)
    else:
        print("Division, floor division, and modulo cannot use zero as divisor.")
    print("Exponent (**):", first ** second)


def show_conditional_examples():
    print("\n--- CONDITIONAL STATEMENTS ---")
    score = get_number("Enter your score (0-100): ")
    if score < 0 or score > 100:
        print("Please enter a score from 0 to 100.")
    elif score >= 90:
        print("Remark: Excellent!")
    elif score >= 75:
        print("Remark: Passed!")
    else:
        print("Remark: Failed. Keep practicing!")


def show_loop_examples():
    print("\n--- LOOPS ---")
    print("For loop example:")
    for number in range(1, 6):
        print("Number:", number)
    print("\nWhile loop example:")
    count = 1
    while count <= 3:
        print("This is repetition number", count)
        count += 1


def show_list_examples():
    print("\n--- LISTS ---")
    fruits = ["Apple", "Banana", "Mango"]
    print("Sample list:", fruits)
    print("First item:", fruits[0])
    print("Items in the list:")
    for fruit in fruits:
        print("-", fruit)
    new_fruit = input("Enter a fruit to add: ").strip()
    if new_fruit:
        fruits.append(new_fruit)
        print("Updated list:", fruits)
    else:
        print("No fruit was added.")


def show_function_examples():
    print("\n--- FUNCTIONS ---")
    def greet(person):
        return "Hello, " + person + "! Welcome to Python."
    def add_numbers(a, b):
        return a + b
    name = input("Enter your name: ").strip() or "Student"
    print(greet(name))
    print("Example: add_numbers(5, 3)")
    print("Output:", add_numbers(5, 3))


def run_user_program():
    print("\n--- RUN YOUR OWN PYTHON PROGRAM ---")
    print("Enter your code one line at a time. Submit a blank line when finished.")
    print("Only run code you wrote or fully understand. This is not a secure sandbox.")
    lines = []
    while True:
        line = input(">>> ")
        if line == "":
            break
        lines.append(line)
    user_code = "\n".join(lines)
    if not user_code.strip():
        print("No code was entered.")
        return
    print("\n--- PROGRAM OUTPUT ---")
    try:
        exec(user_code, {"__builtins__": __builtins__}, {})
    except Exception as error:
        print("Your program has an error:", error)
    print("--- END OF OUTPUT ---")


def show_submenu(title, activity):
    while True:
        print("\n" + "=" * 48)
        print(title.upper())
        print("=" * 48)
        print("1. View lesson and try the example")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            activity()
            pause()
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please select 1 or 0.")


def main():
    print("=" * 54)
    print("       PYTHON FUNDAMENTALS LEARNING HUB")
    print("       ITCS102 - FINAL PROJECT")
    print("       Prepared by: Jalbuena, Kristine Shane C.")
    print("       Section: BSIT - 1B")
    print("=" * 54)
    print("Welcome! Learn and practice the basic concepts of Python.")
    while True:
        print("\n" + "-" * 54)
        print("                    MAIN MENU")
        print("-" * 54)
        print("1.  Print Statements")
        print("2.  Variables")
        print("3.  Operators")
        print("4.  Conditional Statements")
        print("5.  Loops")
        print("6.  Lists")
        print("7.  Functions")
        print("8.  Run My Own Python Program")
        print("9.  About This Project")
        print("0.  Exit")
        choice = input("Choose a topic (0-9): ").strip()
        activities = {
            "1": ("Print Statements", show_print_examples),
            "2": ("Variables", show_variable_examples),
            "3": ("Operators", show_operator_examples),
            "4": ("Conditional Statements", show_conditional_examples),
            "5": ("Loops", show_loop_examples),
            "6": ("Lists", show_list_examples),
            "7": ("Functions", show_function_examples),
        }
        if choice in activities:
            title, activity = activities[choice]
            show_submenu(title, activity)
        elif choice == "8":
            run_user_program()
            pause()
        elif choice == "9":
            print("\nABOUT THIS PROJECT")
            print("Project: Python Fundamentals Learning Hub")
            print("Course: ITCS102 - Fundamentals of Computer Programming")
            print("Prepared by: Jalbuena, Kristine Shane C.")
            print("Section: BSIT - 1B")
            print("Purpose: Demonstrate basic Python concepts through lessons and activities.")
            pause()
        elif choice == "0":
            print("\nThank you for using Python Fundamentals Learning Hub!")
            print("Keep practicing. Happy coding!")
            break
        else:
            print("Invalid choice. Please enter a number from 0 to 9.")


if __name__ == "__main__":
    main()

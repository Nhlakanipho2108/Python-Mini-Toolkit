# =========================================
# MULTI-TOOL PYTHON PROGRAM
# 3 Mini Tools Included:
# 1. Grade Calculator
# 2. To-Do List
# 3. Even or Odd Checker
# =========================================

# Built-in module
import time

# -----------------------------
# FUNCTION 1: GRADE CALCULATOR
# -----------------------------
def grade_calculator():
    print("\n=== GRADE CALCULATOR ===")

    # User input
    name = input("Enter student name: ")
    mark = float(input("Enter student mark (0 - 100): "))

    # Conditions
    if mark >= 75:
        grade = "A"
    elif mark >= 60:
        grade = "B"
    elif mark >= 50:
        grade = "C"
    else:
        grade = "Fail"

    # Output
    print(f"\nStudent: {name}")
    print(f"Mark: {mark}")
    print(f"Grade: {grade}")


# -----------------------------
# FUNCTION 2: TO-DO LIST
# -----------------------------
def todo_list():
    print("\n=== TO-DO LIST ===")

    tasks = []

    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit To-Do List")

        choice = input("Choose an option: ")

        # Add task
        if choice == "1":
            task = input("Enter a task: ")
            tasks.append(task)
            print("Task added successfully!")

        # View tasks
        elif choice == "2":
            if len(tasks) == 0:
                print("No tasks available.")
            else:
                print("\nYour Tasks:")
                for i in range(len(tasks)):
                    print(f"{i + 1}. {tasks[i]}")

        # Remove task
        elif choice == "3":
            if len(tasks) == 0:
                print("No tasks to remove.")
            else:
                for i in range(len(tasks)):
                    print(f"{i + 1}. {tasks[i]}")

                remove = int(input("Enter task number to remove: "))

                if 1 <= remove <= len(tasks):
                    deleted = tasks.pop(remove - 1)
                    print(f"{deleted} removed successfully!")
                else:
                    print("Invalid task number.")

        # Exit
        elif choice == "4":
            print("Exiting To-Do List...")
            break

        else:
            print("Invalid option. Try again.")


# ---------------------------------
# FUNCTION 3: EVEN OR ODD CHECKER
# ---------------------------------
def even_or_odd():
    print("\n=== EVEN OR ODD CHECKER ===")

    number = int(input("Enter a number: "))

    # Arithmetic operator and condition
    if number % 2 == 0:
        print(f"{number} is EVEN.")
    else:
        print(f"{number} is ODD.")


# ---------------------------------
# FUNCTION TO DISPLAY MAIN MENU
# ---------------------------------
def display_menu():
    print("\n================================")
    print("      MULTI-TOOL PROGRAM")
    print("================================")
    print("1. Grade Calculator")
    print("2. To-Do List")
    print("3. Even or Odd Checker")
    print("4. Exit")
    print("================================")


# ---------------------------------
# MAIN PROGRAM
# ---------------------------------
running = True

while running:

    # Show menu
    display_menu()

    # User choice
    option = input("Choose an option: ")

    # Call functions
    if option == "1":
        grade_calculator()

    elif option == "2":
        todo_list()

    elif option == "3":
        even_or_odd()

    elif option == "4":
        print("\nClosing program...")
        time.sleep(1)
        print("Goodbye!")
        running = False

    else:
        print("Invalid choice. Please try again.")



print("=" * 55)
print("       PYTHON FUNDAMENTALS PRACTICE HUB")
print("       NVIDIA - WEEK 1 LEARNING PROJECT")
print("=" * 55)

student_name = input("\nEnter your name: ")

print(f"\nWelcome, {student_name}!")
print("Let's practise Python fundamentals.\n")


def even_or_odd():
    print("\n--- Exercise 1: Even or Odd ---")
    number = int(input("Enter an integer: "))

    if number % 2 == 0:
        print("Result:", number, "is an even number.")
    else:
        print("Result:", number, "is an odd number.")


def number_classifier():
    print("\n--- Exercise 2: Number Classifier ---")
    number = float(input("Enter a number: "))

    if number > 0:
        print("The number is positive.")
    elif number < 0:
        print("The number is negative.")
    else:
        print("The number is zero.")


def largest_number():
    print("\n--- Exercise 3: Largest of Three Numbers ---")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))

    if a >= b and a >= c:
        largest = a
    elif b >= a and b >= c:
        largest = b
    else:
        largest = c

    print("The largest number is:", largest)


def multiplication_table():
    print("\n--- Exercise 4: Multiplication Table ---")
    number = int(input("Enter a number: "))

    print(f"\nMultiplication table of {number}")

    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")


def sum_of_numbers():
    print("\n--- Exercise 5: Sum of Natural Numbers ---")
    number = int(input("Enter a positive integer: "))

    if number <= 0:
        print("Please enter a positive integer.")
        return

    total = 0
    counter = 1

    while counter <= number:
        total += counter
        counter += 1

    print(f"The sum of numbers from 1 to {number} is {total}.")


def show_data_types():
    print("\n--- Python Variables and Data Types ---")

    name = "Python Learner"
    age = 20
    percentage = 85.5
    is_learning = True

    print("Name:", name, "| Type:", type(name).__name__)
    print("Age:", age, "| Type:", type(age).__name__)
    print("Percentage:", percentage, "| Type:", type(percentage).__name__)
    print("Learning:", is_learning, "| Type:", type(is_learning).__name__)


def main_menu():
    while True:
        print("\n" + "=" * 45)
        print("               MAIN MENU")
        print("=" * 45)
        print("1. Even or Odd")
        print("2. Number Classifier")
        print("3. Largest of Three Numbers")
        print("4. Multiplication Table")
        print("5. Sum of Natural Numbers")
        print("6. Explore Python Data Types")
        print("7. Exit")
        print("=" * 45)

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            even_or_odd()
        elif choice == "2":
            number_classifier()
        elif choice == "3":
            largest_number()
        elif choice == "4":
            multiplication_table()
        elif choice == "5":
            sum_of_numbers()
        elif choice == "6":
            show_data_types()
        elif choice == "7":
            print(f"\nThank you, {student_name}!")
            print("Keep learning and exploring Python!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 7.")


main_menu()


# Name: Angelo V. Dela Llarte
# Section: IV-BSIT A
# Activity : P6 - Recursion Toolkit
# Date: November 30, 2026
    

# Base case: n == 0 (0! = 1).
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


# Base cases: n == 0 returns 0, and n == 1 returns 1.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Helper used to display the first n terms (no loop needed).
# Base case: n == 0 returns an empty list.
# Recursive call: fibonacci_series(n - 1) + [fibonacci(n)]
def fibonacci_series(n):
    if n == 0:
        return []
    else:
        return fibonacci_series(n - 1) + [fibonacci(n)]


# Base case: n == 0 (the sum of nothing is 0).
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)


# Base cases: the list is empty (return False) or the first item is the target (return True).
# Recursive call: search(items[1:], target), which checks the rest of the list.
def search(items, target):
    if len(items) == 0:
        return False
    elif items[0] == target:
        return True
    else:
        return search(items[1:], target)


def get_whole_number(prompt, maximum): #ask the user to enter a whole number n and validate that it is within the range of 0 to maximum, then return the valid number
    while True:
        try:
            n = int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if 0 <= n <= maximum:
            return n
        print(f"Please enter a number from 0 to {maximum}.")


def run_factorial(): #ask the user to enter a whole number n and call the factorial function to calculate n!, then display the result
    n = get_whole_number("Enter n: ", 500)
    print(f"{n}! = {factorial(n)}")


def run_fibonacci(): #ask the user to enter a whole number n and call the fibonacci and fibonacci_series functions to calculate the nth Fibonacci number and the first n terms of the Fibonacci series, then display the results
    n = get_whole_number("Enter n (0 to 30): ", 30)
    print(f"Fibonacci number {n} = {fibonacci(n)}")
    print(f"First {n} terms:", fibonacci_series(n))


def run_sum_numbers(): #ask the user to enter a whole number n and call the sum_numbers function to calculate the sum of numbers from 1 to n, then display the result
    n = get_whole_number("Enter n: ", 500)
    print(f"Sum of 1 to {n} = {sum_numbers(n)}")


def run_search(): #ask the user to enter a list of items and a target to search for, then call the search function and display the result
    text = input("Enter the items separated by commas: ")
    items = [item.strip() for item in text.split(",") if item.strip()]
    target = input("Enter the target to search for: ").strip() #search for the target in the list of items and display whether it was found or not
    if search(items, target):
        print(f"True: '{target}' is in the list.")# if the target is found, it displays a message indicating that it is in the list
    else:
        print(f"False: '{target}' is not in the list.") #if target is not found, it displays a message indicating that it is not in the list

    
def main(): #main function that displays a menu for the user to choose from and calls the appropriate function based on the user's choice
    while True:
        print("\n=== Recursion Toolkit ===")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of numbers (1 to n)")
        print("4. Search a list")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()
        if choice == "1":
            run_factorial()
        elif choice == "2":
            run_fibonacci()
        elif choice == "3":
            run_sum_numbers()
        elif choice == "4":
            run_search()
        elif choice == "5":
            print("Program terminated.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

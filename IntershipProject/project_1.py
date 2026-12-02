
def calculator():
    while True:
        print("\n===== PYTHON CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. KM to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == "7":
            print("Thank you for using calculator!")
            break

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice! Try again.")
            continue

        try:
            if choice in ["1", "2", "3", "4"]:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == "1":
                    print("Result:", num1 + num2)

                elif choice == "2":
                    print("Result:", num1 - num2)

                elif choice == "3":
                    print("Result:", num1 * num2)

                elif choice == "4":
                    if num2 == 0:
                        print("Cannot divide by zero!")
                    else:
                        print("Result:", num1 / num2)

            elif choice == "5":
                km = float(input("Enter kilometres: "))
                miles = km * 0.621371
                print("Miles:", miles)

            elif choice == "6":
                celsius = float(input("Enter temperature in Celsius: "))
                fahrenheit = (celsius * 9/5) + 32
                print("Fahrenheit:", fahrenheit)

        except ValueError:
            print("Invalid input! Please enter a number.")


calculator()

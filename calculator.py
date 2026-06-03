def start_calculator():
    print("\nCalculator🧮")
    while True:
        command = input(
            "Type 'start' to begin or 'stop' to exit: "
        ).lower()

        if command == "stop":
            print("Calculator closed")
            break

        elif command == "start":
            try:
                number1 = float(input("Enter first number: "))
                operator = input("Enter operator (+, -, *, /, **): ")
                number2 = float(input("Enter second number: "))

                if operator == "+":
                    print("Result:", number1 + number2)

                elif operator == "-":
                    print("Result:", number1 - number2)

                elif operator == "*":
                    print("Result:", number1 * number2)

                elif operator == "/":
                    if number2 == 0:
                        print("Cannot divide by zero")
                    else:
                        print("Result:", number1 / number2)

                elif operator == "**":
                    print("Result:", number1 ** number2)

                else:
                    print("Invalid operator")

            except ValueError:
                print("Please enter only numbers!")
                continue
        else:
            print("Invalid command")









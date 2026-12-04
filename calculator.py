CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}

def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b

def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]

def miles_to_km(miles):
    return miles / CONVERSION_FACTORS["km_to_miles"]

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]

def currency_converter():
    print("\n--- Currency Converter ---")

    amount = read_number("Enter amount: ")
    rate = read_number("Enter exchange rate (target currency per 1 source currency): ")

    if rate <= 0:
        print("Exchange rate must be greater than zero.")
        return

    result = amount * rate
    print("Converted amount:", round(result, 2))

def unit_converter():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. KM to Miles")
        print("2. Miles to KM")
        print("3. Celsius to Fahrenheit")
        print("4. Fahrenheit to Celsius")
        print("5. KG to Pounds")
        print("6. Currency Converter")
        print("7. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            km = read_number("Enter kilometres: ")
            print("Miles:", round(km_to_miles(km), 2))

        elif choice == "2":
            miles = read_number("Enter miles: ")
            print("Kilometres:", round(miles_to_km(miles), 2))

        elif choice == "3":
            c = read_number("Enter Celsius: ")
            print("Fahrenheit:", round(celsius_to_fahrenheit(c), 2))

        elif choice == "4":
            f = read_number("Enter Fahrenheit: ")
            print("Celsius:", round(fahrenheit_to_celsius(f), 2))

        elif choice == "5":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", round(kg_to_pounds(kg), 2))

        elif choice == "6":
            currency_converter()

        elif choice == "7":
            break

        else:
            print("Invalid choice! Please select 1 to 7.")

def main():
    while True:
        print("\n================================")
        print("   INTERACTIVE CALCULATOR")
        print("================================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4"]:
            num1 = read_number("Enter first number: ")
            num2 = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(num1, num2))

            elif choice == "2":
                print("Result:", subtract(num1, num2))

            elif choice == "3":
                print("Result:", multiply(num1, num2))

            elif choice == "4":
                print("Result:", divide(num1, num2))

        elif choice == "5":
            unit_converter()

        elif choice == "6":
            print("Thank you for using the calculator!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")

if __name__ == "__main__":
    main()

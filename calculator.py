# Functions for basic operations
def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        return "Error! Cannot divide by zero"
    return num1 / num2

# Function to perform calculation
def calculate():
    try:
        num1 = float(input("Enter a number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter another number: "))
        
        if operator == "+":
            print("Answer =", add(num1, num2))
        elif operator == "-":
            print("Answer =", subtract(num1, num2))
        elif operator == "*":
            print("Answer =", multiply(num1, num2))
        elif operator == "/":
            print("Answer =", divide(num1, num2))
        else:
            print("Error! Invalid operator")
            
    except ValueError:
        print("Invalid input! Please enter numeric values.")

# Main loop
while True:
    print("~~~~ SIMPLE CALCULATOR ~~~~")
    print("1. Calculate")
    print("2. Clear Screen")
    print("3. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        calculate()
    elif choice == "2":
        print("\n" * 50)  # Clears the screen by printing empty lines
    elif choice == "3":
        print("Exiting calculator...")
        break
    else:
        print("Invalid choice!")
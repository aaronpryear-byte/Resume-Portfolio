# Aaron Pryear
# COP1000
# Module 4 _ Calculator
# a program that takes two numbers and an operation from the user, then calculates the results.

# Welcome Message
print("Welcome to the Calculator, v1.0.")

# Get input from user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operation = input("Enter an operation (+, -, *, /, %): ")

# Perform the operation
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    result = num1 / num2
elif operation == "%":
    result = num1 % num2

# Print the result
print(f"{num1} {operation} {num2} = {result}")

# Thank you message
print("Thank you for using the Calculator, v1.0!")
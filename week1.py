first_number = input("Enter the first number: ")
second_number = input("Enter the second number: ")
operation = input("Enter the operation (+, -, *, /): ")

if operation == "+":
    result = float(first_number) + float(second_number)
elif operation == "-":
    result = float(first_number) - float(second_number)
elif operation == "*":
    result = float(first_number) * float(second_number)
elif operation == "/":
    result = float(first_number) / float(second_number)
else:
    result = "Invalid operation"

print(first_number, operation, second_number, "=", result)
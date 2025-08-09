# A simple calculator
print("---A simple calculator---")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Press 1 for addition")
print("Press 2 for subtraction")
print("Press 3 for multiplication")
print("Press 4 for division")

operation = int(input("Enter desired operation: "))

if operation == 1:
  print("Addition of the two numbers is: ", num1 + num2)

elif operation == 2:
  print("Subtraction of the two numbers is: ", num1 - num2)

elif operation == 3:
  print("Multiplication of the two numbers is: ", num1 * num2)

elif operation == 4:
  print("Division of the two numbers is: ", num1 / num2)

else:
  print("Invalid input")
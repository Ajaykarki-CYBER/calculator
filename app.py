from module import add, subtract, multiply, divide
from cred import app_name, version, author, description

print("=" * 50)
print(app_name)
print("Version:", version)
print("Author:", author)
print(description)
print("=" * 50)

num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

print("\nSelect Operation")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter your choice (1-4): ")

if choice == "1":
    print("Result =", add(num1, num2))

elif choice == "2":
    print("Result =", subtract(num1, num2))

elif choice == "3":
    print("Result =", multiply(num1, num2))

elif choice == "4":
    print("Result =", divide(num1, num2))

else:
    print("Invalid Choice!")
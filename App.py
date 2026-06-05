from cred import APP_NAME, VERSION
import module

print(f"\n{APP_NAME} - Version {VERSION}\n")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nSelect Operation")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter your choice (1-4): ")

if choice == "1":
    result = module.add(num1, num2)
    print("Result =", result)

elif choice == "2":
    result = module.subtract(num1, num2)
    print("Result =", result)

elif choice == "3":
    result = module.multiply(num1, num2)
    print("Result =", result)

elif choice == "4":
    result = module.divide(num1, num2)
    print("Result =", result)

else:
    print("Invalid Choice")
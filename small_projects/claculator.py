# This is a very simple calculator 

num1 = float(input("Enter your number 1: "))
num2 = float(input("Enter your number 2: "))

print("1. For Addition (+)")
print("2. For Subtraction (-)")
print("3. For Multiplication (*)")
print("4. For Division (/)")

choice = input("Enter your Choice: ")

if choice == "+":
    print("Your Result is: ",num1+num2)
elif choice == "-":
        print("Your Result is: ",num1-num2)
elif choice == "*":
        print("Your Result is: ",num1*num2)
elif choice == "/":
        if num2 != 0:
            print("Your Result is: ",num1/num2)

        else:
            print("Error: Divisioin by zero is not allowe")
else:
      print("Your choice is invalid!:")

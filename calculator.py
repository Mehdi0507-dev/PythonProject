a = float(input("enter a number: "))
b = float(input("enter another number: "))
op = input("enter operation(+, -, /, //, *, %): ")
if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "/":
    print("division by zero not allowed" if b == 0 else a /b)
elif op == "//":
    print("division by zero not allowed" if b == 0 else a // b)
elif op == "*":
    print(a * b)
elif op == "%":
    print("division by zerp not allowed" if b == 0 else a % b)
else:
    print("invalid operation")
a = int(input("Enter a number a: ").strip())
b = int(input("Enter a number b: ").strip())
c = int(input("Enter a number c: ").strip())
d = int(input("Enter a number d: ").strip())
# print("arthemetic-operator")
# print("Addition", a+b)
# print("Subraction", a-b)
# print("Multiplication", a*b)
try:
    print(f"Divison is {(a/b):.2f}")
except ZeroDivisionError:
    print("cannot divide by zero")
# print("modulus", a%b)
# print("exponentions", a**b)

# print(f"the square of (a+b):", ((a+b)**2) )
# print("The sum is: ", (a*b) + (b*c) + (a*c))
# print(f"The sum is: {((a/b) + (b*c) + (a/d) +(b**a) + (a%c)):.2f}")

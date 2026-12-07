# number = input("Enter the your mobile no: ").strip().replace(" ", "")
# if not number:
#     print("Number cannot be empty.")
# elif number.startswith("+91"):
#     digits = number[3:]
#     if digits.isdigit() and len(digits)==10:
#         print(f"This is a valid indian number {number}")
#     else:
#         print("Indian numbers need exactly 10 digits after +91")
# elif number.startswith("+"):
#     print(f"Valid no but not an indian no.")
# else:
#     print(f"This is mot an indian number {number}")

# num= input("Enter the no. ").strip()

# if not num.lstrip("-").isdigit():
#     print("please enter the whole no")
# elif int(num)%2 ==0:
#     print("the no is even no")
# else:
#     print("the no is odd.")

# age = input("Enter the age: ").strip()
# if not age:
#     print("Age can't be empty ")
# elif not age.isdigit():
#     print("Age must be a whole no ")
# else:
#     age = int(age)
#     if age >=100:
#         print("Your'e too old to signup!")
#     elif age >=18:
#         print("You can sign up!")
#     else:
#         print("Your'e too young to sign up!")

# resp = input("Enter the ur response: ")
# if resp =="Y":
#     print("U get the food!")
# elif resp =="N":
#     print("U don't get the food")
# else: 
#     print("Enter Y or N")


# online = False
# if (online):
#     print("U can talk to him")
# else:
#     print("U cant talk to him")

# print("--- Calculator ---")

# operator = input("Enter the operator (+, -, *, /, %): ")

# if operator not in ("+", "-", "*", "/", "%"):
#     print("Enter a valid operator")
# else:
#     A = float(input("Enter the first number: ").strip())
#     B = float(input("Enter the second number: ").strip())

#     if operator == "+":
#         result = A + B
#         print(f"The sum is {result:.2f}")

#     elif operator == "-":
#         result = A - B
#         print(f"The subtraction is {result:.2f}")

#     elif operator == "*":
#         result = A * B
#         print(f"The multiplication is {result:.2f}")

#     elif operator == "/":
#         if B == 0:
#             print("Can't divide by zero")
#         else:
#             result = A / B
#             print(f"The quotient is {result:.2f}")

#     elif operator == "%":
#         if B == 0:
#             print("Can't perform modulus by zero")
#         else:
#             result = A % B
#             print(f"The modulus is {result:.2f}")


marks = input("Enter the marks: ").strip()
if not marks:
    print("Marks cannot be empty.")
elif not marks.isdigit():
    print("Enter a whole number only.")
else:
    marks= int(marks)
    if marks>100:
        print("Marks can't be grater then 100 it always in out of 100")
    elif (marks>=90):
        print("A+")
    elif (marks >=80 and marks <90):
        print("A")
    elif (marks >=70 and marks <80):
        print("B")
    elif (marks >=60 and marks <70):
        print("C")
    elif (marks >=50 and marks <60):
        print("D")
    elif (marks >=40 and marks <50):
        print("E")
    else:
        print("F")
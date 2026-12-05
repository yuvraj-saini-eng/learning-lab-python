name= str(input("Enter ur name: ")).strip()
try:
    age= int(input("Enter ur age: "))
except ValueError:
    print("Age must be a whole number")
    raise SystemExit
city= str(input("Which city u live: ")).strip()
education= str(input("what uve done in education: ")).strip()
university= str(input("Enter ur university name: ")).strip()
while True:
    email= str(input("Enter the ur email id: ")).strip()
    if "@" in email and email.endswith((".com", ".in")):
        break
    print("Enter the correct email-id ur email should have the @, .com/.in")

goal= str(input("Enter ur goal: ")).strip()

print("=" * 30)
print("PROFILE SUMMARY".center(30))
print(f"My name is {name.title()}")
print(f"My current age is {age} and next year i'll turn {age+1}")
print(f"I live in {city.title()}")
print(f"I've done my Graduation in {education.upper()}, from {university.title()}.")
print(f"My email-id is {email.lower()}")
print(f"Length of my name is {len(name)}")
print(f"My goal is to get a job as a {goal.title()} role")
print("=" * 30)











# print("=" * 30)
# print("PROFILE SUMMARY".center(30))
# print("=" * 30)
# print(f"{'Name':<12}: {name.title()}")
# print(f"{'City':<12}: {city.title()}")

# print("=" * 30)
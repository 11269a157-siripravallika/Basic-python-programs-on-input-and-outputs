
# Program to demonstrate Python control structures

# (a) Selection structure - grade classification
marks = int(input("Enter marks: "))

if marks >= 90:
    grade = 'A'
elif marks >= 75:
    grade = 'B'
elif marks >= 60:
    grade = 'C'
else:
    grade = 'F'

print("Grade:", grade)

# (b) Nested if - voting eligibility check
age = int(input("Enter age: "))
has_id = input("Do you have a valid ID? (y/n): ")

if age >= 18:
    if has_id.lower() == 'y':
        print("Eligible to vote")
    else:
        print("Get a valid ID first")
else:
    print("Not eligible to vote")

# (c) Conditional (ternary) expression
num = int(input("Enter a number: "))
result = "Even" if num % 2 == 0 else "Odd"
print(f"{num} is {result}")

# (d) Loop control - break, continue, pass
for i in range(1, 11):
    if i == 5:
        continue
    if i == 9:
        break
    if i == 7:
        pass
    print(i, end=' ')
print()

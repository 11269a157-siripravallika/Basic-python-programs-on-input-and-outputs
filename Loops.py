
# Program to demonstrate Python loops

# (a) Multiplication table using a for loop
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

# (b) Sum of digits using a while loop
num = int(input("Enter a number: "))
temp = num
total = 0

while temp > 0:
    total += temp % 10
    temp //= 10

print(f"Sum of digits of {num} is {total}")

# (c) for-else with enumerate()
words = ["cat", "dog", "cow"]
for index, word in enumerate(words, start=1):
    print(f"{index}. {word}")
else:
    print("Finished listing all words")

# (d) Nested loop - right-angled triangle pattern
rows = 4
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()

# (e) range() with a step value
for i in range(10, 0, -2):
    print(i, end=" ")
print()

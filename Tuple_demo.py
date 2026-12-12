
# Tuple operations, methods and conversion

marks = (68, 74, 68, 91, 74, 68)

print("Tuple:", marks)
print("First element:", marks[0])
print("Last two (slice):", marks[-2:])
print("Length:", len(marks))
print("Min:", min(marks), "Max:", max(marks), "Sum:", sum(marks))
print("Sorted:", sorted(marks))
print("Count of 68:", marks.count(68))
print("Index of first 74:", marks.index(74))

# Concatenation and repetition
extra = (100, 105)
print("Concatenated:", marks + extra)
print("Repeated:", extra * 2)

# Tuple unpacking (including a nested tuple)
a, b, *rest = marks
print("a =", a, "| b =", b, "| rest =", rest)

student = ("Aravind", (82, 91, 74))
name, (m1, m2, m3) = student
print(f"{name}: {m1}, {m2}, {m3}")

# Tuples are immutable - the next line would raise TypeError
# marks[0] = 100

# Conversion to other data structures
print("As list:", list(marks))
print("As set:", set(marks))
print("As dict:", dict(enumerate(marks)))

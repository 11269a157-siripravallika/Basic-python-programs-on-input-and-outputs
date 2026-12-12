
# List operations, methods, comprehension, conversion

fruits = ["mango", "apple", "grape"]
fruits.append("kiwi")
fruits.insert(1, "banana")
fruits.extend(["orange", "fig"])
fruits.remove("grape")
popped = fruits.pop()
print("Popped item:", popped)

fruits.sort()
print("Sorted list:", fruits)
print("Index of 'kiwi':", fruits.index("kiwi"))
print("Count of 'apple':", fruits.count("apple"))
print("Sliced (first two):", fruits[0:2])
print("Reversed copy:", list(reversed(fruits)))

fruits.reverse()
print("In-place reverse:", fruits)

fruits_copy = fruits.copy()
fruits_copy.clear()
print("Copy after clear():", fruits_copy, "| original unaffected:", fruits)
print("Length:", len(fruits))

numbers = [23, 8, 47, 15, 4]
print("Min:", min(numbers), "Max:", max(numbers), "Sum:", sum(numbers))
print("Sorted (descending):", sorted(numbers, reverse=True))

# List comprehension - squares of even numbers 1-10
squares = [n * n for n in range(1, 11) if n % 2 == 0]
print("Squares of evens:", squares)

# Conversion to other data structures
print("As tuple:", tuple(fruits))
print("As set:", set(fruits))
print("As dict (via zip):", dict(zip(fruits, range(len(fruits)))))

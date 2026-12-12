
# Built-in functions

nums = [5, -2, 9, 1, 7]

print("abs(-12):", abs(-12))
print("round(3.14159,2):", round(3.14159, 2))
print("min:", min(nums), "max:", max(nums), "sum:", sum(nums))
print("sorted:", sorted(nums))
print("type(nums):", type(nums), "isinstance(nums, list):", isinstance(nums, list))

# User-defined functions

def area_of_rectangle(length, breadth):
    """Return area of rectangle."""
    return length * breadth

def greet(name, college="SCSVMV"):
    return f"Welcome {name} to {college}!"

def min_max(a, b, c):
    return min(a, b, c), max(a, b, c)

l = float(input("Length:"))
b = float(input("Breadth:"))

print("Area=", area_of_rectangle(l, b))
print(greet("Student"))
print("min_max(10,3,7):", min_max(10, 3, 7))

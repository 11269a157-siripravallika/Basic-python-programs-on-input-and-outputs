
# Program to demonstrate arithmetic, relational, logical,
# bitwise, assignment, identity and membership operators

a = 15
b = 4

# Arithmetic operators
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

# Relational and logical operators
print("a > b:", a > b)
print("a == b:", a == b)
print("(a > b) and (b > 0):", (a > b) and (b > 0))
print("(a < b) or (b > 0):", (a < b) or (b > 0))
print("not (a > b):", not (a > b))

# Bitwise operators
print("a & b:", a & b)
print("a | b:", a | b)
print("a ^ b:", a ^ b)
print("~a:", ~a)
print("a << 1:", a << 1)
print("a >> 1:", a >> 1)

# Compound assignment operators
c = a
c += b; print("c += b ->", c)
c -= b; print("c -= b ->", c)
c *= b; print("c *= b ->", c)
c //= b; print("c //= b ->", c)

# Identity and membership operators
list1 = [1, 2, 3]
list2 = list1
list3 = [1, 2, 3]

print("list1 is list2:", list1 is list2)
print("list1 is list3:", list1 is list3)
print("3 in list1:", 3 in list1)
print("5 not in list1:", 5 not in list1)


# Set operations, methods and conversion

branch_a = {"C", "Python", "Java"}
branch_a.add("SQL")
branch_a.update(["C++", "Python"])
branch_a.discard("Java")
print("Set A:", branch_a)

branch_b = {"Python", "SQL", "R"}
print("Union:", branch_a | branch_b)
print("Intersection:", branch_a & branch_b)
print("Difference (A-B):", branch_a - branch_b)
print("Symmetric difference:", branch_a ^ branch_b)

print("A subset of A|B?", branch_a.issubset(branch_a | branch_b))
print("A superset of {'SQL'}?", branch_a.issuperset({"SQL"}))
print("A disjoint with {'Ruby'}?", branch_a.isdisjoint({"Ruby"}))

branch_c = branch_a.copy()
branch_c.intersection_update(branch_b)
print("Copy after intersection_update:", branch_c)

removed = branch_a.pop()
print("Popped element:", removed, "| Set A now:", branch_a)
print("Length of Set A:", len(branch_a))

# Conversion to other data structures
print("As list:", list(branch_a))
print("As tuple:", tuple(branch_a))

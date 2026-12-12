
# Dictionary operations, methods and key handling

marks = {"Aravind": 82, "Divya": 91, "Karthik": 74}

print("Keys:", list(marks.keys()))
print("Values:", list(marks.values()))
print("Items:", list(marks.items()))
print("Length:", len(marks))
print("Marks of Meena (default 0):", marks.get("Meena", 0))

# Check if a given key exists
name = input("Enter a name to look up: ")
if name in marks:
    print(f"{name} scored {marks[name]}")
else:
    print(f"{name} not found in dictionary")

# Add / update key-value pairs
marks["Meena"] = 88
marks.update({"Karthik": 78, "Ravi": 65})
print("Updated dictionary:", marks)

# setdefault - adds a key only if it is absent
marks.setdefault("Divya", 0)
marks.setdefault("Anu", 70)
print("After setdefault:", marks)

# pop() and popitem()
removed_value = marks.pop("Ravi")
last_item = marks.popitem()
print("Popped 'Ravi':", removed_value, "| Popped last item:", last_item)

# copy() and fromkeys()
marks_copy = marks.copy()
defaults = dict.fromkeys(["Sam", "Lee"], 0)
print("Copy:", marks_copy)
print("fromkeys:", defaults)

# Dictionary comprehension
grade_status = {k: ("Pass" if v >= 60 else "Fail") for k, v in marks.items()}
print("Grade status:", grade_status)

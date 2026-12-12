
import re

text = " Essentials of Computing "
print("Upper:", text.strip().upper())
print("Lower:", text.strip().lower())
print("Title:", text.strip().title())
print("Capitalize:", text.strip().capitalize())
print("Swapcase:", text.strip().swapcase())
print("Word count:", len(text.split()))
print("Joined with '-':", "-".join(text.split()))
print("Replaced:", text.strip().replace("Computing", "Programming"))
print("Find 'of':", text.strip().find("of"))
print("Index of 'of':", text.strip().index("of"))
print("Count of 's':", text.strip().count("s"))
print("Starts with 'Essentials'?", text.strip().startswith("Essentials"))
print("Ends with 'ing'?", text.strip().endswith("ing"))
print("Formatted:", "{} has {} letters".format("Python", len("Python")))
print("Zero-filled:", "7".zfill(3))
print("Centered:", "hi".center(10, "*"))
print("Left justified:", "hi".ljust(10, "-") + "|")
print("Right justified:", "hi".rjust(10, "-"))
print("isalpha 'Hello':", "Hello".isalpha())
print("isdigit '101':", "101".isdigit())
print("isalnum 'CS101':", "CS101".isalnum())
print("isspace '   ':", "   ".isspace())

# Anagram check
w1, w2 = "listen", "silent"
is_anagram = sorted(w1) == sorted(w2)
print(f"'{w1}' and '{w2}' anagram? {is_anagram}")

# Substring check
sentence = "Python makes data structures easy"
print("Contains 'data'?", "data" in sentence)

# Regular expressions - match, search, sub, findall
record = "Roll No: 21CS045, Marks: 87"
print("Match at start:", re.match(r"Roll", record).group())
match = re.search(r"\d+CS\d+", record)
print("Matched roll no:", match.group())
print("Digits masked:", re.sub(r"\d", "*", record))
print("All numbers found:", re.findall(r"\d+", record))

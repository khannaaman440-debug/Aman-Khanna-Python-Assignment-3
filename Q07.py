# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q7. Count digits, alphabets and special characters
text = input("Enter a string: ")
digits = alphabets = special = 0
for char in text:
    if char.isdigit():
        digits += 1
    elif char.isalpha():
        alphabets += 1
    else:
        special += 1
print("Digits =", digits)
print("Alphabets =", alphabets)
print("Special characters =", special)

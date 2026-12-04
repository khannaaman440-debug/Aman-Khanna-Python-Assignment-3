# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q11. Count occurrences of a particular character
text = input("Enter a string: ")
character = input("Enter the character to count: ")
if len(character) == 1:
    print("Occurrences =", text.count(character))
else:
    print("Please enter exactly one character.")

# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q12. Find first and last occurrence using string methods
text = input("Enter a string: ")
character = input("Enter a character: ")
if len(character) == 1:
    print("First occurrence index =", text.find(character))
    print("Last occurrence index =", text.rfind(character))
else:
    print("Please enter exactly one character.")

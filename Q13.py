# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q13. Check whether a string starts and ends with a character
text = input("Enter a string: ")
character = input("Enter a character: ")
if len(character) == 1:
    print("Starts with character:", text.startswith(character))
    print("Ends with character:", text.endswith(character))
else:
    print("Please enter exactly one character.")

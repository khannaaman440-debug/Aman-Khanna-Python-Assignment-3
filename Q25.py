# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q25. Check whether two strings are equal ignoring case
first = input("Enter first string: ")
second = input("Enter second string: ")
if first.casefold() == second.casefold():
    print("Strings are equal (ignoring case).")
else:
    print("Strings are not equal.")

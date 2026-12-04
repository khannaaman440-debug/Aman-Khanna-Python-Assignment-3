# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q43. Find the index of a specified element in a list
numbers = [10, 20, 30, 40, 50]
value = int(input("Enter element to search: "))
if value in numbers:
    print("Index =", numbers.index(value))
else:
    print("Element not found.")

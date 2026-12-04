# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q34. Delete an element at a specified index using pop()
numbers = [10, 20, 30, 40, 50]
index = int(input("Enter index to remove: "))
if -len(numbers) <= index < len(numbers):
    removed = numbers.pop(index)
    print("Removed element:", removed)
    print("Updated list:", numbers)
else:
    print("Invalid index.")

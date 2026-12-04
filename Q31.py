# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q31. Insert an element at a specified position in a list
numbers = [10, 20, 40, 50]
position = int(input("Enter index for insertion: "))
value = int(input("Enter value to insert: "))
if 0 <= position <= len(numbers):
    numbers.insert(position, value)
    print("Updated list:", numbers)
else:
    print("Invalid index.")

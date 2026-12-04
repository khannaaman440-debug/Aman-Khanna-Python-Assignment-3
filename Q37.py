# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q37. Find the second-largest distinct element in a list
numbers = [10, 40, 20, 40, 30, 10]
unique_numbers = sorted(set(numbers), reverse=True)
if len(unique_numbers) >= 2:
    print("Second-largest element =", unique_numbers[1])
else:
    print("A second-largest distinct element does not exist.")

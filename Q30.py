# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q30. Count even and odd elements in a list
numbers = [10, 15, 22, 33, 40, 51]
even_count = odd_count = 0
for number in numbers:
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Even elements =", even_count)
print("Odd elements =", odd_count)

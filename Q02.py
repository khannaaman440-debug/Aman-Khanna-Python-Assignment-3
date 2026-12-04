# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q2. Count vowels in a string
text = input("Enter a string: ")
count = 0
for char in text.lower():
    if char in "aeiou":
        count += 1
print("Number of vowels =", count)

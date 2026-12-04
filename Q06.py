# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q6. Count uppercase and lowercase characters
text = input("Enter a string: ")
upper_count = lower_count = 0
for char in text:
    if char.isupper():
        upper_count += 1
    elif char.islower():
        lower_count += 1
print("Uppercase characters =", upper_count)
print("Lowercase characters =", lower_count)

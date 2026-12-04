# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q49. Demonstrate tuple immutability and create a modified tuple
values = (10, 20, 30)
print("Original tuple:", values)
try:
    values[0] = 100
except TypeError:
    print("Tuples are immutable; an element cannot be changed.")
modified = (100,) + values[1:]
print("Modified tuple using concatenation:", modified)

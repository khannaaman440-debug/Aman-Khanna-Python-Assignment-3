# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q44. Demonstrate copy() and direct assignment
original = [10, 20, 30]
copied = original.copy()
assigned = original

original.append(40)
print("Original list:", original)
print("Copied list (independent):", copied)
print("Assigned list (same object):", assigned)

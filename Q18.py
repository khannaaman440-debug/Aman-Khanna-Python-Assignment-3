# Student: Aman Khanna
# Roll Number: 250000101008
# Subject: Programming for Problem Solving (Python)

# Q18. Find the longest word in a sentence
sentence = input("Enter a sentence: ")
words = sentence.split()
if words:
    longest = max(words, key=len)
    print("Longest word =", longest)
    print("Length =", len(longest))
else:
    print("No words were entered.")

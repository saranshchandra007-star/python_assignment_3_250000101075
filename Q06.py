# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 3 - Question 06

text = input("Enter a string: ")
upper = lower = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
print("Uppercase:", upper)
print("Lowercase:", lower)

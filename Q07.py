# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 3 - Question 07

text = input("Enter a string: ")
digits = alphabets = special = 0
for ch in text:
    if ch.isdigit():
        digits += 1
    elif ch.isalpha():
        alphabets += 1
    else:
        special += 1
print("Digits:", digits)
print("Alphabets:", alphabets)
print("Special characters:", special)

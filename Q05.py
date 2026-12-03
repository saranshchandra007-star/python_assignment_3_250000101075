# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 3 - Question 05

text = input("Enter a string: ")
if text.lower() == text[::-1].lower():
    print("Palindrome")
else:
    print("Not a palindrome")

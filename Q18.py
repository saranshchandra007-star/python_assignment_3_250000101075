# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 3 - Question 18

sentence = input("Enter a sentence: ")
words = sentence.split()
if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
else:
    print("No words entered.")

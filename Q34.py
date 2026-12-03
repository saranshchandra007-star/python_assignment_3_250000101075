# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 3 - Question 34

numbers = [10, 20, 30, 40, 50]
index = int(input("Enter index to remove: "))
if 0 <= index < len(numbers):
    removed = numbers.pop(index)
    print("Removed:", removed)
print(numbers)

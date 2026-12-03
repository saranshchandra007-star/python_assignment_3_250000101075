# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 3 - Question 37

numbers = [10, 40, 20, 50, 30, 50]
unique = sorted(set(numbers), reverse=True)
if len(unique) >= 2:
    print("Second largest:", unique[1])
else:
    print("Second largest does not exist.")

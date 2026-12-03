# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 3 - Question 40

first = [1, 2, 3, 4]
second = [3, 4, 5, 6]
common = []
for item in first:
    if item in second and item not in common:
        common.append(item)
print("Common elements:", common)

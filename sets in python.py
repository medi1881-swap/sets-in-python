#Question: Write a program to remove duplicate elements from a list using a set.Example:Input:[10, 20, 20, 30, 40, 40, 50]Output:{10, 20, 30, 40, 50}
# Program to remove duplicate elements from a list using a set
list1 = [10, 20, 20, 30, 40, 40, 50]
set1 = set(list1)
print(set1)
#Question: Write a program to find the numbers missing between the minimum and maximum values of a list.Example:Input:[2, 5, 8]Output:3 4 6 7
list2 = [2, 5, 8]
min_val = min(list2)
max_val = max(list2)
missing_numbers = [num for num in range(min_val + 1, max_val) if num not in list2]
print(*missing_numbers)
#Question: Write a program to input two sets and display:UnionIntersectionDifference (Set1 − Set2)Example:Set 1: {1, 2, 3, 4}Set 2: {3, 4, 5, 6}Output:Union: {1, 2, 3, 4, 5, 6}Intersection: {3, 4}Difference: {1, 2}
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)

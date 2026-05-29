list1 = [1, 2, 3, 4, 5 ]
list2 = [3, 5, 4]

difference = list(set(list1) - set(list2))

print(difference)  # Output: [1, 2]
def sum_tuples(list_of_tuples):

    return [sum(t) for t in list_of_tuples]

# Test Case 1
list1 = [(1, 2), (2, 3), (3, 4)]
print(sum_tuples(list1))

# Test Case 2
list2 = [(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)]
print(sum_tuples(list2))
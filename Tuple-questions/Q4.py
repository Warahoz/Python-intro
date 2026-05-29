def tuple_to_integer(tup):

    str_digits = [str(num) for num in tup]

    return int("".join(str_digits))

# Test Case 1
tup1 = (1, 2, 3)
print(tuple_to_integer(tup1))

# Test Case 2
tup2 = (10, 20, 40, 5, 70)
print(tuple_to_integer(tup2))
def move_zeros(numbers):
    non_zeros = []
    zeros = []

    for num in numbers:
        if num == 0:
            zeros.append(num)
        else:
            non_zeros.append(num)
            
    return non_zeros + zeros

original_list = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]

shuffled_list = move_zeros(original_list)

print("Original list:")
print(original_list)

print("Move all zero digits to end of the said list of numbers:")
print(shuffled_list)


def concatenate_range(sample_list, n):
    result = []

    for i in range(1, n + 1):
        for letter in sample_list:
            combined_item = letter + str(i)
            result.append(combined_item)

    return result
my_list = ['p', 'q']
number = 5

final_output = concatenate_range(my_list, number)
print(final_output)
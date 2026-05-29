def column_averages(tuple_of_tuples):
    averages = []
    
    for column in zip(*tuple_of_tuples):
        col_average = sum(column) / len(column)
        averages.append(col_average)
        
    return averages

# Test Case 1
tuple1 = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
print("Average value of the numbers (Case 1):")
print(column_averages(tuple1))

# Test Case 2
tuple2 = ((1, 1, -5), (30, -15, 56), (81, -60, -39), (-10, 2, 3))
print("\nAverage value of the numbers (Case 2):")
print(column_averages(tuple2))
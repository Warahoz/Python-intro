sample_list = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
expected_output = []

for t in sample_list:
 
    new_tuple = t[:-1] + (100,)
    expected_output.append(new_tuple)

print("Expected Output:")
print(expected_output)
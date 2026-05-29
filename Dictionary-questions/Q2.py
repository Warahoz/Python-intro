sample_data = [{"V":"S001"}, {"V": "S002"}, {"VI": "S001"}, {"VI": "S005"}, {"VII":"S005"}, {"V":"S009"},{"VIII":"S007"}]

unique_values = set()

for dictionary in sample_data:

    for val in dictionary.values():
        unique_values.add(val)

print("Expected Output :")
print(f"Unique Values: {unique_values}")
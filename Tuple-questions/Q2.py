sample_data = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')]

expected_output = [t for t in sample_data if t]

print("Expected output:")
print(expected_output)
def process_numbers(numbers):
    rounded_numbers = []
    
    for num in numbers:
        rounded_numbers.append(round(num))
        
    min_val = min(rounded_numbers)
    max_val = max(rounded_numbers)
    
    unique_sorted = sorted(set(rounded_numbers))
    
    multiplied_results = []
    for num in unique_sorted:
        multiplied_results.append(str(num * 5))
        
    print("Minimum value:", min_val)
    print("Maximum value:", max_val)
    print("Result:")
    print(" ".join(multiplied_results))

original_list = [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
print("Original list:")
print(original_list)
process_numbers(original_list)
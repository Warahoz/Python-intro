original_dict = {'Cierra Vega': 175, 'Alden Cantrell': 180, 'Kierra Gentry': 165, 'Pierre Cox': 190}

filtered_dict = {name: marks for name, marks in original_dict.items() if marks > 170}

print("Marks greater than 170:")
print(filtered_dict)
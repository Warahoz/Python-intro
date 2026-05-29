data = [{'Math': 90, 'Science': 92}, {'Math': 89, 'Science': 94}, {'Math': 92, 'Science': 88}]
# Extracting Science
science_values = [score['Science'] for score in data]
print("Extract a list of values where subject = Science")
print(science_values)
# Extracting Math
math_values = [score['Math'] for score in data]
print("\nExtract a list of values where subject = Math")
print(math_values)
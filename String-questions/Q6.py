def insert_space(text):
    result = ""

    for char in text:
        if char.isupper():
            result += " " + char
        else:
            result += char
    return result.strip()

print(insert_space('HelloWorld'))  # Output: 'Hello World'
print(insert_space('Python'))  # Output: 'Python'
print(insert_space('PythonExercisesPracticeSolution'))  # Output: 'Python Exercises Practice Solution'
print(insert_space('PythonExercises'))  # Output: 'Python Exercises'
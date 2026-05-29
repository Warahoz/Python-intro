def delete_occurrence(text, char_to_delete):
    result = ""

    for char in text:
        if char != char_to_delete:
            result += char

    return result

print(delete_occurrence('hello world', 'o'))  # Output: 'hell wrld'
print(delete_occurrence('Delete all occurrences of a specified character in a given string', 'a'))       # Output: 'Delete all occurrences of  specified character in  given string'
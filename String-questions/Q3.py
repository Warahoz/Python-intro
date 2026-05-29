def remove_duplicates(text):
    result = ""
    for char in text:
        if char not in result:
            result += char
    return result

print(remove_duplicates('hello'))  # Output: 'helo'
print(remove_duplicates('banana'))  # Output: 'ban' 
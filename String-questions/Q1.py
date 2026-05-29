def first_three(text):
     if len(text) < 3:
            return text
     else:
            return text[:3]
     
print(first_three('Python'))   
print(first_three('Py'))    
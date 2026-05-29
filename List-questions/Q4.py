def lists_to_dictionaries(names, codes):
    result = []

    for i in range(len(names)):
        color_dict = {
            'color_name': names[i],
            'color_code': codes[i]
        }
        result.append(color_dict)
    return result

color_names = ["Black", "Red", "Maroon", "Yellow"]
color_codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]

print(lists_to_dictionaries(color_names, color_codes))
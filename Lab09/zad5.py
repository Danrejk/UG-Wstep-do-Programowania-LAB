def invert(dictionary):
    result = {}
    for key, value in dictionary.items():
        if value not in result:
            result[value] = []
        result[value].append(key)
    return result

print(invert({"a": 1, "b": 2, "c": 1}))

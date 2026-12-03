import json


def count_chars(text):
    """Returns a dictionary with the number of each character in the string."""
    result = {}
    for char in text:
        if char in result:
            result[char] += 1
        else:
            result[char] = 1
    return result


text = input()
print(json.dumps(count_chars(text), separators=(",", ":")))
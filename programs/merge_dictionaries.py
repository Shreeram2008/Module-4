# Dictionary Operations in Python: Merging Two Dictionaries

dict1 = {'a': 10, 'b': 20}
dict2 = {'b': 30, 'c': 40}

def merge():
    merged = {**dict1, **dict2}
    return merged

print("First dictionary:", dict1)
print("Second dictionary:", dict2)
print("Merged dictionary:", merge())

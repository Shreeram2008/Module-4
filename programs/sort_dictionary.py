# Dictionary: Sort a Dictionary by Keys and Values

fruits = {
    'banana': 'yellow',
    'apple': 'red',
    'cherry': 'crimson',
    'date': 'brown'
}

sorted_by_keys = dict(sorted(fruits.items()))
sorted_by_values = dict(sorted(fruits.items(), key=lambda item: item[1]))

print("Original dictionary:", fruits)
print("Sorted by keys:", sorted_by_keys)
print("Sorted by values:", sorted_by_values)

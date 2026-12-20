# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

This Python program demonstrates how to sort a dictionary:
- Alphabetically by keys
- Alphabetically by values

---

## 🎯 Aim

To write a Python program that sorts a dictionary's:
- Keys in alphabetical order
- Values in alphabetical order

---

## 🧠 Algorithm

1. **Start the program.**
2. **Define** a dictionary with key-value pairs.
3. **Sort by Keys**:
   - Use `sorted(dictionary.items())`
   - Convert the result to a dictionary using `dict()`
4. **Sort by Values**:
   - Use `sorted(dictionary.items(), key=lambda item: item[1])`
   - Convert the result to a dictionary using `dict()`
5. **Display** the original and sorted dictionaries.
6. **End the program.**

---

## 🧪Program

**Source File:** [sort_dictionary.py](programs/sort_dictionary.py)

```python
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
```

![sort_dictionary.py Source Code](screenshots/sort_dictionary_code.png)

## Sample Output

```text
Original dictionary: {'banana': 'yellow', 'apple': 'red', 'cherry': 'crimson', 'date': 'brown'}
Sorted by keys: {'apple': 'red', 'banana': 'yellow', 'cherry': 'crimson', 'date': 'brown'}
Sorted by values: {'date': 'brown', 'cherry': 'crimson', 'apple': 'red', 'banana': 'yellow'}
```

## Result

The Python program to sort a dictionary alphabetically by both keys and values was implemented, executed, and verified successfully.

![sort_dictionary.py Execution Result](screenshots/sort_dictionary_output.png)



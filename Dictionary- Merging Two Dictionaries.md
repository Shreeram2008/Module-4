## Dictionary Operations in Python: Merging Two Dictionaries

## 🎯 Aim
To write a Python program that merges **two dictionaries** and combines their key-value pairs.

## 🧠 Algorithm
1. Define two dictionaries `dict1` and `dict2` with some key-value pairs.
2. Define a function `merge()` that merges the two dictionaries using the `**` unpacking operator.
   - The merged result will combine keys from both dictionaries. If a key exists in both, the value from `dict2` will overwrite that from `dict1`.
3. Call the `merge()` function and print the merged dictionary.

## 🧾 Program

**Source File:** [merge_dictionaries.py](programs/merge_dictionaries.py)

```python
# Dictionary Operations in Python: Merging Two Dictionaries

dict1 = {'a': 10, 'b': 20}
dict2 = {'b': 30, 'c': 40}

def merge():
    merged = {**dict1, **dict2}
    return merged

print("First dictionary:", dict1)
print("Second dictionary:", dict2)
print("Merged dictionary:", merge())
```

![merge_dictionaries.py Source Code](screenshots/merge_dictionaries_code.png)

## Output

```text
First dictionary: {'a': 10, 'b': 20}
Second dictionary: {'b': 30, 'c': 40}
Merged dictionary: {'a': 10, 'b': 30, 'c': 40}
```

## Result

The Python program defining `merge()` using the `**` unpacking operator to merge `dict1` and `dict2` was implemented, executed, and verified successfully.

![merge_dictionaries.py Execution Result](screenshots/merge_dictionaries_output.png)


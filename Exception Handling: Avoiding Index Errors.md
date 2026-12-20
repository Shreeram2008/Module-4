# Exception Handling in Python: Avoiding Index Errors

## 🎯 Aim
To write a Python program that handles an **IndexError** when trying to access an element beyond the available range of a list.

## 🧠 Algorithm
1. Define a list `list1` with some integer elements.
2. Use a **try-except** block:
   - In the `try` block, attempt to access an index that is out of range (e.g., `list1[5]`).
   - In the `except` block, catch the error and print a custom message `"You're out of list range"`.
3. Print the result based on whether the index access succeeds or fails.

## 🧾 Program

**Source File:** [avoid_index_error.py](programs/avoid_index_error.py)

```python
# Exception Handling in Python: Avoiding Index Errors

list1 = [10, 20, 30]

try:
    print("Element at index 5:", list1[5])
except IndexError:
    print("You're out of list range")
```

![avoid_index_error.py Source Code](screenshots/avoid_index_error_code.png)

## Output

```text
You're out of list range
```

## Result

The Python program using a `try...except` block to handle `IndexError` when accessing an out-of-range list index was implemented, executed, and verified successfully.

![avoid_index_error.py Execution Result](screenshots/avoid_index_error_output.png)


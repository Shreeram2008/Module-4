# File Handling in Python: Count Lines Not Starting with 'T'

## 🎯 Aim
To write a Python program that counts the number of lines in a text file `story.txt` that do **not** start with the alphabet `'T'`.

## 🧠 Algorithm
1. Open the file `story.txt` in **read mode**.
2. Initialize a counter `count` to zero.
3. Iterate through each line of the file:
   - Check if the first character of the line is **not** `'T'`.
   - If the line does not start with `'T'`, increment the `count` by 1.
4. After processing all lines, print the `count` value, which represents the number of lines that do not start with `'T'`.

## 🧾 Program

**Source File:** [count_lines_not_t.py](programs/count_lines_not_t.py) (with sample input file [story.txt](story.txt))

```python
# File Handling in Python: Count Lines Not Starting with 'T'

count = 0

with open("story.txt", "r") as file:
    for line in file:
        if not line.startswith("T"):
            count += 1

print("Number of lines not starting with 'T':", count)
```

![count_lines_not_t.py Source Code](screenshots/count_lines_not_t_code.png)

## Output

```text
Number of lines not starting with 'T': 3
```

## Result

The Python program to read `story.txt` and count lines not starting with `'T'` was implemented, executed, and verified successfully.

![count_lines_not_t.py Execution Result](screenshots/count_lines_not_t_output.png)


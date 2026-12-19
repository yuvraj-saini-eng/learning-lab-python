# FDE Journey: Progress Log

Learning Python from scratch, one experiment at a time.
Repo: learning-lab-python | Editor: VS Code | Python 3.13

---

## Day 1 (01-12-2026): Setup, errors, first programs

**Setup**

- Installed VS Code and Python, ran code from the Terminal
- Fixed Code Runner so `input()` works (enabled "Run In Terminal")

**Learned**

- `print()` with `sep`, `input()`, `if / else`, factorial with `math.factorial`
- Error types:
  - Syntax error: missing `()` in print, missing `:`, bad indentation
  - Runtime error: `TypeError` (`"6" < 5`)
  - Logic error: `5 is grater than 5` (used `<` instead of `<=`)
- `input()` always returns text, so convert with `int()`
- Identifiers: naming rules, keywords (`keyword.kwlist`), case sensitivity, snake_case

**Mistakes and fixes**

- `print num` needs brackets: `print(num)`
- `else` must line up with `if`
- Output tab is read-only, so `input()` hangs there; use the Terminal

---

## Day 2 (02-12-2026): Variables, data types, strings

**Learned**

- Variables and dynamic typing (a name can point to a new value or type)
- Memory size with `sys.getsizeof`
- Types: `int`, `float`, `str`, `bool`, `list`, `complex`
- Scientific notation (`5e2`) and power (`2 ** 4`)
- Strings: indexing, negative indexing, slicing, step slicing (`[::-1]`),
  concatenation, `strip`, `replace`, `upper`, `lower`, `split`, `len`
- Error types: `NameError`, `KeyError`, `IndexError`

**Mistakes and fixes**

- `"20" + "25"` gave `2025` because quotes make strings
- `type[...]` needs round brackets: `type([...])`
- A stray `e` in `2e**4` gave `SyntaxError: invalid decimal literal`
- `replace("Yuvz", ...)` did nothing because the text didn't match exactly
- `name[-1:-4]` printed nothing; slices move left to right unless step is negative

---

## Day 3 (03-12-2026): Type conversion, operators

**Learned**

- Type conversion: `int()`, `float()`, `str()`, `bool()`, `list()`, `round()`
- `int(3.9)` cuts off the decimal; `round(2.5)` gives 2
- `bool()` is False only for empty or zero values
- `try / except ValueError` and a `while True` loop that asks until input is valid
- `strip()`, `lstrip()`, `rstrip()`, `strip("-")`
- f-strings: only `{ }` is evaluated; `{x=}` and `:.2f` formatting
- Arithmetic operators: `+ - * / // % **` (built a small calculator)
- Comparison operators: `== != > < >= <=`, chaining, text comparison

**Mistakes and fixes**

- `type("the sum is", result)` crashed: `type()` takes one argument
- `type(result)` inside quotes in an f-string printed as text
- `{x + 5}` crashed because `x` from `input()` was text
- `a**a + b**b + 2*a*b` gave 3421 instead of 81; should be `a**2 + b**2 + 2*a*b`

---

## Next

## Day 3 (03-12-2026): Type conversion and first operators

**Learned**

- Type conversion: `int()`, `float()`, `str()`, `bool()`, `list()`, `round()`
- `int(3.9)` cuts off the decimal; `round(2.5)` gives 2
- `try / except ValueError` with a `while True` loop that re-asks until input is valid
- `strip()`, `lstrip()`, `rstrip()`
- f-strings: only `{ }` is evaluated; `{x=}` and `:.2f`
- Arithmetic and comparison operators; built a small calculator

**Mistakes and fixes**

- `type("text", result)` crashed: `type()` takes one argument
- `type(result)` inside f-string quotes printed as plain text
- `{x + 5}` crashed because `input()` returns text
- `a**a + b**b + 2*a*b` gave 3421 instead of 81

---

## Day 4 (04-12-2026): Logical, assignment, identity, membership operators

**Learned**

- `and`, `or`, `not`; `or` returns the first truthy value, `and` the first falsy
- Assignment shortcuts: `+=`, `-=`, `*=`, `//=`, `%=`, `**=`; swap with `a, b = b, a`
- `is` vs `==`; `c = a` shares one list, `.copy()` makes a new one
- `in` / `not in` on strings, lists, dicts (dict checks keys only)
- Precedence and associativity (`**` is right to left)
- First `git commit` and `git push` to GitHub

**Mistakes and fixes**

- `ValueError: too many values to unpack` (4 values for 3 variables)
- `print(n, type)` instead of `type(n)`

---

## Day 5 (05-12-2026): Week 1 scripts

**Built**

- `profile_summary.py`: cleans input, validates age and email in loops, formatted summary
- `area_calculator.py`: rectangle, circle, triangle with `math.pi`
- `shopping_cart.py`: price, quantity, discount

**Learned**

- `try/except` is for crashes (`int("abc")`); `if/else` is for wrong-but-valid values (a bad email)
- `tempCodeRunnerFile.py` comes from running selected text in Code Runner; add it to `.gitignore`
- Rename files with underscores, not hyphens

---

## Day 7 (07-12-2026): Week 2 starts: decisions

**Practiced `if / elif / else`**

- Mobile number check, even/odd, age check, Y/N response, calculator, marks and grades

**Lessons**

- Use `startswith()` for prefixes, not `in`
- `else` takes no condition, and it also catches garbage input
- It is `elif`, not `elsif`
- Validate input before converting it
- Order conditions from strict to loose
- A missing `not` before `isdigit()` reversed the logic
- Test boundary values (99 / 100 / 101)

**Open**

- Fix the `marks >= 100` boundary bug
- Next: `while` loops, `for` and `range`, lists, tuples, dicts, sets, slicing
- Week 2 deliverable: command-line task tracker (CLI v0.1) with a README

## Day 8 (08-12-2026): Week 2, nested if/else and first while loops

**Learned**

- Nested `if / elif / else`: every `else` must line up with the `if` it belongs to
- Closed gaps in conditions (500 to 999 was falling into the wrong branch)
- `while` loop parts: start value, condition, change
- Infinite loops and `Ctrl + C`
- `try/except` before `float()` so `abc` doesn't crash

**Practiced**

- Nested if/else: money, hungry, restaurant program
- `while` loop printing a name 5 times, with empty-name check
- Numbers 1 to 10, even numbers 2 to 20

**Mistakes and fixes**

- Extra `else` with no matching `if` gave a SyntaxError
- `l += 2` inside an `if` froze the loop (infinite loop)
- Boundary values 100 and 500 fell through to the wrong branch

---

## Day 9 (09-12-2026): Week 2, while loop patterns

**Learned**

- Running total: `total += n`, print once after the loop
- Off-by-one bugs: start value, `<=` vs `<`, print before update
- `while True` + `break` for input validation
- Sentinel exit value (`q`) with `.strip()` and `.lower()`
- `"q" in food.lower()` as a rule inside a loop

**Built**

- Sum 1 to 100 (5050) and even sum (2550)
- Table of 7
- Re-ask until name is not empty
- Food loop that rejects words containing q, quits on `q`
- Validated number input (1 to 20) with empty, `isdigit()`, and range checks

**Mistakes and fixes**

- `sum += 1` instead of `sum += n`; renamed `sum` to `total` (built-in name)
- `print(total)` inside the loop printed every running total
- Table started at `i = 0`, so it printed `7 x 0` (and `7 x 11` before the order fix)
- `.strip` without `()` stored a method, not text
- `input()` result not stored (`input(...)` instead of `name = input(...)`)

**Next**

- `for` loops and `range`
- Lists, tuples, dicts, sets, slicing
- Week 2 deliverable: command-line task tracker with a README

## Day 10 (10-12-2026): Week 2, for loops

**Learned**

- `for` over a string, a list and `range()` (all three forms)
- `enumerate`, `break`, `continue`
- Accumulators: `total += i`, `fact *= i`
- `if` before the loop validates the whole input; `if` inside decides per item
- Never name a variable `list` or `sum` (built-in names)

**Built**

- Vowel filter and vowel count
- Timer with `time.sleep`
- Sum of odd and even numbers, sum 1 to N, factorial, multiplication table

## Day 11 (11-12-2026): Week 2, Nested Loops

**Learned**

- Nested `for` loops: an inner loop executes completely for each outer-loop iteration.
- Nested `while` loops: initialize and update the inner counter correctly.
- How outer and inner loop variables interact.
- Using `end=" "` to print values on the same line.
- Using `print()` to move to the next line after each row.
- Generating number patterns using nested loops.
- Using arithmetic expressions inside nested loops.
- Understanding `break` and `continue` inside nested loops.

**Practiced**

- Printing coordinate pairs using two nested loops.
- Generating floor and room combinations.
- Increasing number patterns:
  ```text
  1
  1 2
  1 2 3
  1 2 3 4
  ```
- Repeating the row number:
  ```text
  1
  2 2
  3 3 3
  4 4 4 4
  ```
- Generating addition and multiplication grids.
- Creating multiplication-based triangular patterns.
- Controlling nested loops using `break` and `continue`.
- Printing rectangular patterns using nested `while` loops.
- Generating triangular patterns using nested `while` loops.

**Important Lessons**

- The outer loop controls the rows.
- The inner loop controls the elements inside each row.
- Reset the inner `while` counter for every outer iteration.
- `break` terminates the nearest enclosing loop, not automatically both loops.
- `continue` skips the remaining statements in the current iteration.
- Indentation determines which loop owns each statement.

---

## Day 12 (12-12-2026): Week 2, Collections (Lists, Tuples, Sets, Dictionaries)

**Learned**

### Lists

- Creating lists using `[]`
- Indexing and negative indexing
- Slicing (`[start:end]`, `[::-1]`)
- `append()`, `insert()`, `pop()`, `remove()`
- `count()`, `sort()`
- Storing user input in a list using a `for` loop
- Removing duplicates using `set()`
- Converting list items to lowercase with list comprehensions

### Tuples

- Creating tuples using `()`
- Single-element tuple syntax `(value,)`
- Indexing and slicing
- `count()` and `index()`
- Tuples are immutable (cannot use `append()`, `insert()`, `remove()`, `pop()`)
- Concatenation using `+`

### Sets

- Creating sets using `{ }`
- Automatic duplicate removal
- `add()`, `remove()`
- Membership tests using `in`
- Sets are unordered and do not support indexing

### Dictionaries

- Creating dictionaries using key-value pairs
- Accessing values using keys
- Adding and updating entries
- Deleting entries using `del`
- Checking keys with `in`
- Using `get()`, `keys()`, `values()`, and `items()`
- Looping through dictionaries with `for key, value in dict.items()`
- Creating dictionaries dynamically using user input
- Difference between string keys `"3"` and integer keys `3`
- Introduction to nested dictionaries

**Practiced**

- Creating and modifying collections interactively
- User-driven list and dictionary creation
- Player-position dictionary exercises
- Duplicate removal and normalization using `.lower()`
- Dictionary iteration and display formatting

**Important Lessons**

- `append()` and `insert()` modify a list and return `None`
- `input()` always returns a string unless converted
- Sets keep only unique values
- Tuples cannot be modified after creation
- Dictionary keys must be unique
- `"3"` and `3` are different dictionary keys
- Collections can be combined with loops and conditions to build useful CLI programs

**Next**

- Build Week 2 deliverable: CLI Task Tracker v0.1
- Start Functions (`def`)
- Begin Week 3: Functions, Files, JSON, and Error Handling

## Day 12 (12-12-2026): Week 2 Project

### Built

- Grocery Tracker CLI

### Features

- Add item
- List items
- Update quantity
- Delete item
- Search item
- Calculate total bill

### Concepts Practiced

- Lists of dictionaries
- Menu-driven programs
- CRUD operations
- Loops and conditions
- Running totals
- User input validation

## Day 18: Modules

- A module is a .py file; import runs the whole file once.
- import x / from x import y / import x as z
- if **name** == "**main**": runs only when the file is run directly.
- sys.path = folders Python searches, in order; it holds FOLDERS, not files.
- "C:\Users\..." needs r"..." or I get a unicode error.
- Never name my file random.py / math.py (shadows the real module).

## Day 19: File read / write

- open() with a bare name is relative to the TERMINAL's folder; Path(**file**).parent / "name" always works.
- with open(...) as f: closes the file automatically (context manager).
- 'r' read, 'w' write (ERASES first), 'a' append (adds to end).
- f.write() adds no newline; add \n myself.
- Filter copy: for line in rf: if "ERROR" in line: wf.write(line)
- print() shows on screen; only wf.write() puts it in the file.
- Always use encoding="utf-8" for text files.

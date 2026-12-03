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

- Logical (`and`, `or`, `not`), assignment (`+=`), identity (`is`), membership (`in`), binary operators
- Age-category exercise (child, teen, adult, senior)
- Rename files to underscores; add `.gitignore`
- Push repo to GitHub and write the Week 1 deliverable script

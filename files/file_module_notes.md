# File handling notes: open(), modes, read, write, append

## The basic pattern

```python
with open("notes.txt", "r", encoding="utf-8") as f:
    text = f.read()
```

- `open(path, mode, encoding=...)` opens the file and returns a file object.
- `as f` gives the open file the name `f` inside the block.
- `with` is a context manager: it closes the file automatically when the block ends, even after an error.
- Use the file only inside the block. Copy what I need into a variable (`text`, `lines`).
- Always use `encoding="utf-8"` for text files.

## Path rule

- `open("notes.txt")` looks in the TERMINAL's current folder, not the script's folder.
- Safe way: `Path(__file__).parent / "notes.txt"` (from pathlib import Path)
- FileNotFoundError = wrong path or wrong working folder.

## Modes

| Mode   | Meaning        | If the file exists             | If it doesn't     |
| ------ | -------------- | ------------------------------ | ----------------- |
| `"r"`  | read (default) | reads it                       | FileNotFoundError |
| `"w"`  | write          | ERASES it, then writes         | creates it        |
| `"a"`  | append         | adds to the END                | creates it        |
| `"r+"` | read and write | keeps content, cursor at start | FileNotFoundError |

- `"w"` erases the file the moment it opens, even if I write nothing.
- Never open an INPUT file with `"w"`: the data is gone before I read it.
- `"a"` never erases. Run it 3 times and the file grows 3 times.
- Test I did: `"a"` three times -> 6 lines; then `"w"` once -> back to 2 lines.

## Reading (3 ways)

```python
with open(path, encoding="utf-8") as f:
    whole = f.read()          # one string with all text
with open(path, encoding="utf-8") as f:
    lines = f.readlines()     # list of lines, each ends with \n
with open(path, encoding="utf-8") as f:
    for line in f:            # one line at a time (best for big logs)
        print(line.strip())   # strip() removes the \n
```

- Each line ends with `\n`, so printing it gives a blank line. Use `line.strip()`.
- `repr(text)` shows the hidden `\n` characters.

## Writing

```python
with open("out.txt", "w", encoding="utf-8") as f:
    f.write("first line\n")
    f.write("second line\n")
```

- `write()` adds NO newline. Add `\n` myself.
- `f.writelines(list_of_strings)` writes many strings (each needs its own `\n`).
- `print()` shows on the screen. Only `f.write()` puts text in the file.

## Reading and writing together (2 files in one with)

```python
with open("notes.txt", "r", encoding="utf-8") as rf, open("text.txt", "w", encoding="utf-8") as wf:
    for line in rf:
        wf.write(line)        # copies the file
```

Filter while copying (the log explorer move):

```python
with open("sample.log", encoding="utf-8") as rf, open("errors.txt", "w", encoding="utf-8") as wf:
    for line in rf:
        if "ERROR" in line:
            wf.write(line)
```

- `rf` = file I read from, `wf` = file I write to. Both close automatically.
- If the input file doesn't exist, the error happens first.

## Cursor (read and write the same file)

- A file has a cursor: the place where the next read or write happens.
- Reading and writing both move it forward. `f.seek(0)` moves it back to the start.
- Writing overwrites what is at the cursor. Example: wrote "test", `seek(0)`, wrote "b" -> "best".
- Reading twice gives nothing the second time, because the cursor is at the end. `seek(0)` fixes it.
- `"r+"` reads and writes the same file; writing starts at the cursor and overwrites.

## Common mistakes

- Opening the input file with `"w"` (erases it).
- Using the file after the `with` block: ValueError: I/O operation on closed file.
- Forgetting `\n` in `write()`.
- Printing instead of `wf.write()` and wondering why the file is empty.
- Bare file name + wrong terminal folder -> FileNotFoundError.

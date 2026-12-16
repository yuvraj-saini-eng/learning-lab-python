'''
### Reading files
- with open("file") as f: for line in f: print(line)
- open() looks in the terminal's current folder, not the script's folder.
- FileNotFoundError = wrong path. Fixed with open("function/sample.log").
- Safe path: Path(__file__).parent / "sample.log"
- Each line ends with \n, so use line.strip() to remove the blank lines.
'''


with open("function/sample.log") as f:
    for line in f:
        print(line)
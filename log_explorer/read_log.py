'''
### Reading files
- with open("file") as f: for line in f: print(line)
- open() looks in the terminal's current folder, not the script's folder.
- FileNotFoundError = wrong path. Fixed with open("function/sample.log").
- Safe path: Path(__file__).parent / "sample.log"
- Each line ends with \n, so use line.strip() to remove the blank lines.
'''


with open("sample.log", encoding="utf-8") as rf:
    with open ("error.txt", "w", encoding="utf-8") as wf:
        for line in rf:
            if "ERROR" in line:
                print(line.strip())
                wf.write(line)
with open('text.txt', 'w') as f:
    f.write("test")
    f.seek(0)
    f.write("b")

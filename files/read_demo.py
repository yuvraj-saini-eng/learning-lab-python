# from pathlib import Path                         #Loads the Path tool from Python's built-in pathlib module.
# path = Path(__file__).parent / "notes.txt" 

# with open(path) as f:                            #opens the file for reading
    # lines = f.readlines()
    # print(repr(lines))
    # print(type(lines))
    # text= f.read()
    # print(text)
    # for line in f:
    #     print(line.strip())

# another method 
# with open('notes.txt', 'r') as f:

#     size_of_read=10
#     f_content= f.read(size_of_read)
#     print(f_content, end='*')
#     f.seek(1)
#     f_content= f.read(size_of_read)
#     print(f_content)


    # while len(f_content)>0:
    #     print(f_content,end="*")
    #     f_content= f.read(10)
    # print(f.tell())





# both read and write 
# with open('notes.txt', 'r') as rf:
#     with open('text.txt', 'w') as wf:
#         for line in rf:
#             # wf.write(line)

with open('log_out.txt', 'a') as f:
    f.write("another line\n")
    f.write("another line\n")
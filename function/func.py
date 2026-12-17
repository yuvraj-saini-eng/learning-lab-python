'''
A function is code with a name that you can run any time, from anywhere, as many times as you like.
What return does
- `return` sends a value from inside the function back to the line that called it.
- The function ends as soon as `return` runs. Lines after it never run.
- A function with no `return` gives back `None`.
print vs return
- print  = SHOWS a value on the screen. Nothing is saved.
- return = GIVES the value back to the program, so I can store it or use it.


Parameter: the blank slot in the definition.
Argument: the real value you pass in when calling.
'''




def greet(name):     #parameter
    print(f"Hello {name}")

for i in range(1,6):
    print(i)

greet("start")   #argunents
i=0
while i<20:
    i+=2
    if i==6:
        continue
    print(i)
else:
    print(i)

greet("end")

# def print_evens (limit):
#     i=0
#     while i<limit:
#         i+=2
#         if i==6:
#             continue
#         print(i)

# print_evens(10)
# print("end")
# print_evens(20)


# def square(n):
#     return n*n

# result= square(4)
# print(result)
# print(square(5))

# def square_print(n):
#     print(n*n)

# def square_return(n):
#     return n*n

# a = square_print(4)     
# b = square_return(4)   

# print(a)   
# print(b)    

# total= square_return(5)+ square_return(6)
# print(total)

# def text():
#     return 2

# x= text()
# print(x)

# def even(n):
#     if n%2==0:
#         return True
#     return False

# print(even(5))
# print(even(4))
# print(even(10))
# def square(n):
#     return n * n

# total = square(4) + square(3)    # I USE the result → return
# print(total)
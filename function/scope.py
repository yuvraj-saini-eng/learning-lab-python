'''
### Scope
- Variables created inside a function stay inside (NameError outside).
- A function can read outside (global) variables.
- Assigning inside creates a NEW local variable, even with the same name.
- Parameters are local too.
- To change an outside value: count = add_one(count)
'''

# def f():
#     a = 3
#     return a + 1

# print(f())
# result= f()
# print(result)


x = 7
# def g():
#     return x*2
# print(g())
# result = g()
# print(result)

# print(x)

# n=1
# def h(n):
#     n=n+100
#     return n
# print(h(n))
# print(h(5))
# print(n)






n=0
def count(n):
    n= n +1
    return n

count(4)
print(count)

result = count(5)
print(result)
'''
## Lists and functions
- Pass a list as an argument, loop inside, return a result.
- Build a new list inside the function (found = []) and return it.
- A list passed in is the SAME list, not a copy: append/remove/sort change the original.
- items = [] inside only makes a new local list; the original is unchanged.
- Use items.copy() or sorted(items) to avoid changing the caller's list.
- Never use [] as a default parameter; use None.
'''

def total(numbers):
    result=0
    for n in numbers:
        result +=n
    return result
list=[10,55,48,65]
ll= total(list)
print(ll)

def only_error(lines):
    found=[]
    for line in lines:
        if "ERROR" in line:
            found.append(line)
    return found
logs = ["INFO ok", "ERROR disk full", "WARN slow", "ERROR timeout"]
errors= only_error(logs)
print(errors)
print(len(errors))


def add_things(items, new):
    items.append(new)
shoping= ["milk"]
add_things(shoping, "eggs")
print(shoping)

def reset(items):
    items=[]
nums=[5,1,4,3,2]
reset(nums)
print(nums)
print(len(nums))
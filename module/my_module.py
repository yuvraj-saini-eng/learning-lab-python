'''
In Python, a module is simply a .py file that contains code—such as functions, classes, and variables—that
 can be imported and reused in other programs. It helps organize code into separate, manageable parts
 and prevents naming conflicts by providing its own namespace.
'''
def square(n):
    return n*n


def find_index(to_search, target):
    for i,  value in enumerate(to_search):
        if value == target:
            return i
    return -1    

if __name__ == "__main__":
    print("Testing my module directly!")

test= "Text string"
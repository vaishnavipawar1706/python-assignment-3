# Diff Between print() and return and exlain with fun ex.

# print()
'''print() is used for showing results, it cannot be used later in program 
   and display output on screen.
'''
def add():
    a = 10
    b = 11
    print(a + b)
add()     # 21

# return
''' return sends a value back to the caller
    returned value can be stored in a variable and reused
    mainly for giving result back from a function'''

def add():
    a = 10
    b = 10
    return a + b
res = add()
print(res)   #20  here 20 returned by fun and store in result.

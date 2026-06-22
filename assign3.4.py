'''
write a fun that does not return anything but prints a message.
Explain the default return value of such a function'''

#function that does not return anything
def hello():
    print("hello world")
hello()       # hello world  

''' even if a function does not have a return statement, python automatically returns None'''

def hello():
    print("Hello world")
res = hello()
print(res)

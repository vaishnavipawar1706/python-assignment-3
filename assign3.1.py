'''
User Defined Function

A use defined function is a function created by the programmer to perform specific task. 
it helps in reusing code, makes program shorter and easier to understand
'''

#function to accept 2 no.s and return their multiplication

def multiply(no1, no2):
    ans = no1 * no2
    return ans

val1 = int(input("enter first no:"))

val2 = int(input("enter second no:"))

ret = multiply(val1, val2)

print("Multiplication is :", ret)


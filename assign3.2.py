" difference between function with parameters and without parameters"

#function with parameter

'''Accepts values (arguments) when called. more flexible bcaz it can work with diff inputs
   input values are passed to the fun, making it reusable for diff data'''

def addition(no1, no2):
    ans = no1 + no2
    return ans
res = addition(10,11)
print(res)                # 21

# function without parameter

''' No input is passed to the function'''

def fun():
    print("Jay Ganesh...")
fun()
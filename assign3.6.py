# Write a program to display
#data type / memory address / Size in bytes of variable entered by the user.

import sys

x = int(input("Enter any value:"))

print("data type of x:",type(x))

print("Memory address of x:",id(x))

print("Size in bytes:",sys.getsizeof(x))
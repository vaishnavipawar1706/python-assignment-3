#Explain why the following code works without declaration and compare with c

''' In python we don't need to declare a variable before using it
    It automatically assign datatype (int)
    This is possiblr bcaz python is dynamically typed lang.'''
x = 100
print(x)    # 100

'''In C variable must be declared before using it'''

#include <stdio.h>

int main()
{
    int x = 10;
    printf("%d",x);
    return 0;
}




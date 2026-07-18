"""
Argument vs Parameters (Semantics)

def my_func(a, b):
    # code here

In context a, b are parameters of my_func; a, b variables local to my_func
When we call the function

x = 10
y = 'a'

my_func(x, y)

x and y are the arguments of my_func
Also note that x and y are passed by reference
Memory addresses of x and y are passed

It's OK to mix up these terms and everyone will understand

x = 10
y = 'a'
my_func(x, y)

def my_func(a, b):
    # code here

Module scope x and y; memory addresses for x and y;
My func gets references to memory x and y
Function scope a gets reference to same object as passed x; same with b and y

"""
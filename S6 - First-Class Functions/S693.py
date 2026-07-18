"""
Partial Functions
Reducing Function Arguments

def my_func(a, b, c):
    print(a, b, c)

def fn(b, c):
    return my_func(10, b, c)

fn(20, 30) -> 10, 20, 30
f = lambda b, c: my_func(10, b, c)
f(20, 30) -> 10, 20, 30

from functools import partial

f = partial(my_func, 10)
f(20, 30) -> 10, 20, 30

def my_func(a, b, *args, k1, k2, **kwargs):
    print(a, b, args, k1, k2, kwargs)

def f(b, *args, k2, **kwargs):
    return my_func(10, b, *args, k1='a', k2=k2, **kwargs)

f = partial(my_func, 10, k1='a')

Handling more complex arguments

def pow(base, exponent):
    return base ** exponent

square = partial(pow, exponent=2)
cube = partial(pow, exponent=3)

square(5) = 25
cube(5) = 125
cube(base=5) = 25
square(5, exponent=3) = 125 (OVERRIDES VALUES)

Beware!!
You can use variables when creating partials; similar issue when using default values for arguments

def my_func(a, b, c):
    print(a, b, c)

a = 10
f = partial(my_func, a)

memory address of 10 is baked into partial

f(20, 30)

a = 100

a now points to different memory address but partial still points to original object(10)
If a is mutable (e.g. list) then its contents can be changed
"""
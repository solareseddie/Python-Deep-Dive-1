"""
Decorators - Part I
Recall closure example

def counter(fn):
    count = 0
    def inner(*args, **kwargs):
        nonlocal count
        count += 1
        print('Function {0} was called {1} times'.format(fn.__name__, count))
        return fn(*args, **kwargs)
    return inner

Using *args, **kwargs means we can call any function with any combination of positional and keyword arguments.

def add(a, b=0):
    return a + b

add = counter(add)

result = add(1, 2) -> Function add was called 1x, result = 3

We essentially modified our add function by wrapping it inside another function by adding functionality
We can say we decorated add with function counter
We call counter a decorator function

In general a decorator function:
- takes a function as an argument
- returns a closure (usually)
- the closures usually accepts any combination of parameters
- run some code in the inner function (closure)
- closure function calls the original function using the arguments passed to the closure
- returns whatever is returned by that function call

outer function (fn):                        #closure with fn
> inner function (*args, **kwargs)          #closure
>> does something (e.g. increment count)    #closure
>> returns fn(*args, **kwargs)              #closure

Decorators and the @ symbol
We saw counter was a decorator and we could decorate add function by: add = counter(add)
In general, if func is a decorator we can decorate another function my_func by:

my_func = func(my_func)

This is so common we can write as

@counter
def add(a, b):
    return a + b

or

@func
def my_func(...):
    ...

Introspection of Decorator Functions

def counter(fn):
    count = 0
    def inner(*args, **kwargs):
        nonlocal count
        count += 1
        print('Function {0} was called {1} times'.format(fn.__name__, count))
        return fn(*args, **kwargs)
    return inner

@counter
def mult(a, b, c=1):
    return a * b + c

we could have written

mult = counter(mult)

mult.__name__ -> inner (mult's name changed when we decorated it and they're not the same function after all)
help(mult) -> help on function inner in module __main__: inner(*args, **kwargs)
We have also lost our docstring and even original function signature

One approach to fixing this

def counter(fn):
    count = 0
    def inner(*args, **kwargs):
        nonlocal count
        count += 1
        print('Function {0} was called {1} times'.format(fn.__name__, count))
        return fn(*args, **kwargs)
    inner.__name__ = fn.__name__
    inner.__doc__ = fn.__doc__
    return inner

But this doesn't fix losing the function signature
Python provides us with a special function to do this

The functools.wraps function
The functools modules has a wraps function that we can use to fix the metadat of our inner function in our decorator

from functools import wraps

Wraps function is itself a decorator; needs to know our original function (fn)

def counter(fn):
    count = 0
    def inner(*args, **kwargs):
        nonlocal count
        count += 1
        print('Function {0} was called {1} times'.format(fn.__name__, count))
        return fn(*args, **kwargs)
    inner = wraps(fn)(inner)
    return inner

def counter(fn):
    count = 0
    @wraps(fn)
    def inner(*args, **kwargs):
        nonlocal count
        count += 1
        print('Function {0} was called {1} times'.format(fn.__name__, count))
        return fn(*args, **kwargs)
    return inner

@counter
def mult(a, b, c=1):
    return a * b * c

help(mult) -> help on function mult in module __main__:
inspect.signature(mult) -> <Signature (a: int, b:int, c: int=1)>

You don't have to use @wraps but will make debugging easier
"""
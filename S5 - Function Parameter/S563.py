"""
Positional and Keyword Arguments
Positional Arguments
Most common way of assigning arguments to parameters via the order which they are passed

def my_func(a, b):
    # CODE

my_func(10, 20)
a = 10 and b = 20

my_func(20, 10)
a = 20 and b = 10

Default Values
A positional argument can be made optional by specifying a default value for corresponding parameter

def my_func(a, b=100):
    # CODE

my_func(10, 20)
a = 10 and b = 20

my_func(5)
a = 5 and b = 100

Need to pass in  as many arguments that are not optional
Consider a case with three arguments and one optional

def my_func(a, b = 100, ):
    # CODE

How do you call function without second parameter?
my_func(5, 25) ??? b or c for 25? Python can't tell and doesn't work; can't define function like this either
If positional paraneter defined with default value every positional argument after must have default value

def my_func(a, b=5, c=10):
    # CODE

my_func(1) -> a = 1, b = 5, c = 10
my_func(1, 2) -> a = 1, b = 2, c = 10
my_func(1, 2, 3) -> a = 1, b = 2, c = 3

What if we want to omit the second value?

Keyword Arguments (named arguments)
my_func(a=1, c=3) -> a = 1, b = 5, c = 3
my_func(1, c=3) -> a = 1, b = 5, c = 3

Positional arguments can optionally be specified by paramter name; whether or not parameters have default values

def my_func(a, b, c):
    # CODE

my_func(1, 2, 3) -> a = 1, b = 2, c = 3
my_func(1, 2, c=3) -> a = 1, b = 2, c = 3
my_func(a=1, b=2, c=3) -> a = 1, b = 2, c = 3
my_func(c=3, a=1, b=2) -> a = 1, b = 2, c = 3

But once you use a named argument, all arguments thereafter must be named as well
my_func(c = 1, 2, 3) DOES NOT WORK
my_func(1, b=2, 3) DOES NOT WORK
my_func(1, b=2, c=3) WORKS
my_func(1, c=3, b=2) WORKS

Default arguments may still be omitted

def my_func(a, b=2, c=3):
    # Code

my_func(1) -> a = 1, b = 2, c = 3
my_func(a=1, b=5) -> a = 1, b = 5, c = 3
my_func(c=0, a=1) -> a = 1, b = 2, c = 0
"""
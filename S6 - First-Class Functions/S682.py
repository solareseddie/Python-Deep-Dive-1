"""
Lambda Expressions
We already know how to create functions using def statement
Lambda expressions are another way of creating functions; aka anonymous functions

lambda [parameter list]: expression

lambda: keyword
parameter list: parameter list (optional)
expression: expression is evaluated and returned when lambda function is called; body of function

The expression returns a function object; that evaluates and returns the expression when it is called
It can be assigned to a variable and passed as an argument to another function
It is a function, just like one created with def

Ex/
lambda x: x**2
lambda x, y: x + y
lambda: 'hello'
lambda s: s[::-1].upper()

type(lambda: x: x**2) -> function
Note that these expressions are function objects, but are not named "anonymous functions"
Lambdas, or anonymous functions, are not equivalent to closures
Lambdas can be closures but are just regular functions

Assigning a lambda to a variable name
my_func = lambda x: x**2
type(my_func) -> function
my_func(3) -> 9
my_func(4) -> 16

Identical to
def my_func(x):
    return x**2

type(my_func) -> function
my_func(3) -> 9
my_func(4) -> 16

Passing as an argument to another function

def apply_func(x, fn):
    return fn(x)


apply_func(3, lambda x: x**2) -> 9
apply_func(2, lambda x: x + 5) -> 7
apply_func('abc', lambda x: x[1:] * 3) -> bcbcbc

equivalently

def fn_1(x):
    return x[1:] * 3

apply_func('abc', fn_1) -> bcbcbc

Memory addresses are different but functionally the same

Limitations
The "body" of the lambda limited to a single express
No assignments (lambda x: x = 5, lambda x: x = x + 5) CANT DO THIS
No annotations (lambda x: int : x*2) CANT DO THIS
Single logical line of code -> line-continuation is oky, but still just one expression
"""
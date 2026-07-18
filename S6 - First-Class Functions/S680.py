"""
Docstrings
help(x) function returns docs if available for x; we can document functions to achieve same results using docstrings (PEP 257)
If first line in function body is a string (by itself) it will be intepreted as a docstring

def my_func(a):
    "documentation for my_func"
    return a
    
help(my_func) -> my_func(a) & documentation for my_func

Multi-line docstrings are achieved using multi-line strings using triple delimiters
Where are docstrings stored?
In the function's __doc__ property

def fact(n):
    ""Calculates n! (factorial function)

    Inputs:
        n: non-negative integer
    Returns:
        the factorial of n
    ""

fact.__doc__ -> calculates n! (factorial function) \n \n Inputs: \n n: non-negative integer\n Returns:\n the factorial of n\n
help(fact) -> fact(n) Calculates n! (factorial function) etc..

Function Annotations
Function annotations give us addditional way to document our functions (PEP 3107)

def my_func(a: <expression>, b: <expression>) -> <expression>:
    pass

def my_func(a: 'a string', b: 'a positive integer') -> 'a string':
    return a * b

help(my_func) -> my_func(a: 'a string', b: 'a positive integer')
my_func.__doc__ -> empty string

Annotations can be any expression

def my_func(a: str, b: 'int > 0') -> str:
    return a*b

def my_func(a: str, b: [1, 2, 3]) -> str:
    return a*b

x = 3
y = 5
def my_func(a: str) -> 'a repeated' + str(max(x, y)) + ' times':
    return a*max(x, y)

help(my_func) -> my_func(a: str) -> 'a repeated 5 times'

Recall default values def creates statements, annotation expressions are defined as well and max may affect how it runs
Annotation will not be updated as it defaults once

Default values, *args, **kwargs can still be used

def my_func(a: str = 'xyz', b: int = 1) -> str:
    pass

def my_func(a: str = 'xyz', *args: 'additional parameters', b: int = 1, **kwargs: 'additional keyword only params) -> str:
    pass

Where are annotations stored?
In the __annotations__ property of the function; it's a dictionary where keys are param names and key is return and values are annotations

def my_func(a: 'info on a', b: int) -> float:
    pass

my_func.__annotations__ -> {'a': 'info on a', 'b': int, 'return': float}

Where does Python use docstrings and annotations? It doesn't. Mainly used by external tools and modules
Ex/ Apps that generate documentation for your code (Sphinx)
Docstrings and annotations are entirely optional and do not force anything in Python code
We'll look at enhanced version of annotations in type hints section

"""
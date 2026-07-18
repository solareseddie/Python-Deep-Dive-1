"""
Function Introspection
Functions are first-class objects; have attributes (__doc__, __annotations__)
We can attach our own attributes

def my_func(a,b):
    return a+b

my_func.category = 'math'
my_func.sub_category = 'arithmetic'

print(my_func.category) -> math
print(my_func.sub_category) -> arithmetic

The dir() function
dir() built-in function that returns list of valid attributes of object
dir(my_func) -> list of valid attributes of object; will have category and sub_category created functions

Function Attributes:
__name__ -> name of function
__defaults__ -> tuple containing positional parameter defaults
__kwdefaults__ -> tuple containing keyword parameter defaults

def my_func(a, b=2, c=3, *, kw1, kw2=2):
    pass

my_func.__name__ -> my_func
my_func.__defaults__ -> (2, 3)
my_func.__kwdefaults__ -> {'kw2': 2}

__code__

def my_func(a, b=1, *args, **kwargs):
    i = 10
    b = min(i, b)
    return a*b

my_func.__code__ -> <code object my_func at 0x00020EEF...>
This __code__ object itself has various properties, which include:
co_varnames paramter and local variables
my_func.__code__.co_varnames -> ('a', 'b', 'args', 'kwargs', 'i'); parameter first then local variable names
co_argcount number of parameters
my_func.__code__.co_argcount -> 2
does not count *args and **kwargs

The inspect Module
import inspect
ismethod(obj), isfunction(obj), isroutine(obj), etc..
What's the difference between a function and a method?
Classes and objects have attributes - an object that is bound to class or object
An attribute that is callable is called a method

def my_func():
    pass

def MyClass:
    def func(self):
        pass

my_obj = MyClass()

func is bound to my_obj an instance of MyClass
isfunction(my_func) -> True
ismethod(my_func) -> False
isfunction(my_obj.func) -> False
ismethod(my_obj.func) -> True
isroutine(my_func) -> True
isroutine(my_obj.func) -> True

Code Introspection
Can recover source code of functions/methods
inspect.getsource(my_func) -> string containing entire def statement including annotations, docstrings, etc..

We can find out in which module our function was created
inspect.getmodule(my_func) -> <module '__main__'>
inspect.getmodule(print) -> <module 'builtins' (built-in)>
inspect.getmodule(math.sin) -> <module 'math' (built-in)>

Function Comments
# setting up variable
i = 10

# TODO: Implement function
# some additional notes
def my_func(a, b=1):
    # comment inside my_func
    pass

inspect.getcomments(my_func) -> # TODO: implement function \n some additional notes
Many IDE's support the TODO comment to flag functions and other callables
Note that this is not the same as docstrings

Callable Signatures
inspect.signature(my_func) -> Signature instance
Contains an attribute called parameters
Dictionary of parameter names (keys) and metadata about params (values)
keys -> parameter name
values -> object with attributes such as name, default, annotation, kind

kind POSITIONAL_OR_KEYWORD; VAR_POSITIONAL; KEYWORD_ONLY; VAR_KEYWORD; POSITIONAL_ONLY

def my_func(a: 'a string', b: int = 1, *args: 'additional pos args', kw1: 'first kw', kw2: 'second kw', **kwargs: 'additional kw only') -> str:
    ""does something
    or other""
    pass

for param in inspect.signature(my_func).parameter.values():
    print('Name:', param.name)
    print('Default:', param.default)
    print('Annotation:', param.annotation)
    print('Kind:', param.kind))
"""
"""
Recall from iterable unpacking
a, b, c = (10, 20, 30) -> a = 10, b = 20, c = 30

def func1(a, b, c):
    # code

func1(10, 20, 30) -> a = 10, b = 20, c = 30

*args
Recall also:
a, b, *c = 10, 20, 'a', 'b' -> a = 10, b = 20, c = ['a', 'b']
Similar with positional arguments

def func1(a, b, *c):
    # code

func1(10, 20, 'a', 'b') -> a = 10, b = 20, c = ('a', 'b')
NOTE c is a TUPLE not a LIST
The * parameter is arbitrary and make it whatever you want
Customary to use *args

*args exhausts positional arguments; cannot add positional arguments after *args

def func1(a, b, *args, d)
    # CODE

func1(10, 20, 'a', 'b', 100) NOT WORk XXXX

The definition is OKAY but not CALLING the function; doesn't work quite the same as iterable unpacking

Unpacking Arguments

def func1(a, b, c):
    # code

l = 10, 20, 30
func1(l) DOES NOT WORK
unpack list first then pass to function
func1(*l) -> a = 10, b = 20, c = 30
"""
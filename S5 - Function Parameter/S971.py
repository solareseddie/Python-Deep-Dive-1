"""
Keyword Arguments
Positional parameters can be optionally passed as keyword arguments

def func(a, b, c):
    # code

func(1, 2, 3) -> a = 1, b = 2, c = 3
func(a=1, c=3, b=2) -> a = 1, b = 2, c = 3

Using named arguments entirely ip to the caller

Mandatory Keyword Arguments
We can make them mandatory and make sure we exhausted positional parameters

def func(a, b, *args, d):
    # code

In this case *args exhausts all positional arguments and d MUST be passed as a keyword

func(1, 2, 'x', 'y', d=100) -> a = 1, b = 2, args = ('x', 'y'), d = 100
func(1, 2, d = 100) -> a = 1, b = 2, args = (), d = 100
func(1, 2) ERROR NEEDS KWARGS

We can omit any mandatory positional arguments

def func(*args, d):
    # code

func(1, 2, 3, d = 100) -> args = (1, 2, 3), d = 100
func(d = 100) -> args = (), d = 100

We can force no positional arguments at all

def func(*, d):
    # code

*indicates the end of positional arguments

func(1, 2, 3, d = 100) ERROR NO POSITIONAL ARGS
func(d = 100) -> d = 100

Putting it all together

def func(a, b = 1, *args, d, e = True):
    # code

def func(a, b = 1, *, d, e = True):
    # code

a: mandatory positional argument
b: optional positional argument
*args: catch all  for any (optional) additional positional arguments
*: no additional positional arguments allowed
d: mandatory keyword argument
e: optional keyword argument
"""
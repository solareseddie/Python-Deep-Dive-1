"""
**kwargs (keyword arguments)
*args used to scoop up remaining amount of positional arguments; tuple; args is arbitrary * is the real performer
**kwargs scoops up remaining amount of remaining keyword arguments; dictionary; kwargs is arbitrary ** is the real performer
**kwargs can be specified even if positional arguments have not been exhausted (unlike keyword-only arguments)
No parameter can come after **kwargs
Ex/

def func(*, d, **kwargs):
    # code

func(d=1, a=2, b=3); d -> 1, kwargs: {'a':2, 'b':3}
func(d=1); d -> 1, kwargs -> {}

Ex/

def func(**kwargs):
    # code

func(a=1, b=2, c=3) -> kwargs -> {'a':1, 'b':2, 'c':3}
func() -> kwargs -> {}

Ex/

def func(*args, **kwargs):
    # code

func(1, 2, a = 10, b = 20); args -> (1, 2); kwargs -> {'a':10, 'b':20}
func(); args -> (); kwargs -> {}
"""
# kwargs
def func(**others):
    print(others)


func(a = 1, b = 2, c = 3)


def func(*args, **kwargs):
    print(args)
    print(kwargs)


# func(1, 2, 3, x = 100, y = 200, 12)
func(1, 2, 3, x = 100, y = 200)


def func(a, b, *, d, **kwargs):
    print(a)
    print(b)
    print(d)
    print(kwargs)


func(1, 2, d=10, x=100, y=200)


def func(a, b, **kwargs):
    print(a)
    print(b)
    print(kwargs)


func(1, 2, x=100, y=200)


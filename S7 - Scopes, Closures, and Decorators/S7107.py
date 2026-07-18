def counter(fn):
    count = 0

    def inner(*args, **kwargs):
        nonlocal count
        count += 1
        print('Function {0} (id={1}) was called {2} times'.format(fn.__name__, id(fn), count))
        return fn(*args, **kwargs)

    return inner


def add(a: int, b: int = 0):
    """
    Adds two values
    """
    return a + b


help(add)
print(id(add))

add = counter(add)
print(id(add))

help(add)

print(add(10, 20))
print(add(20, 40))
print(add(10))


def mult(a: int, b:int, c:int=1, *, d):
    """
    Multiplies four values
    """
    return a * b * c * d


print(mult(1, 2, 3, d=4))
print(mult(1, 2, d=4))

mult = counter(mult)

help(mult)
print(mult(1, 2, 3, d=4))
print(mult(1, 2, d=4))

mult = counter(mult)


@ counter
def my_func(s:str, i:int) -> str:
    return s * i


help(my_func)
print(my_func('a', 10))
help(mult)


print(mult.__name__)
print(mult.__doc__)


def counter(fn):
    count = 0

    def inner(*args, **kwargs):
        """
        this is the inner closure
        :param args:
        :param kwargs:
        :return:
        """
        nonlocal count
        count += 1
        print('Function {0} (id={1}) was called {2} times'.format(fn.__name__, id(fn), count))
        return fn(*args, **kwargs)

    return inner


def mult(a: int, b:int, c:int=1, *, d):
    """
    Multiplies four values
    """
    return a * b * c * d


mult = counter(mult)
help(mult)


def counter(fn):
    count = 0

    def inner(*args, **kwargs):
        """
        this is the inner closure
        :param args:
        :param kwargs:
        :return:
        """
        nonlocal count
        count += 1
        print('Function {0} (id={1}) was called {2} times'.format(fn.__name__, id(fn), count))
        return fn(*args, **kwargs)
    inner.__name__ = fn.__name__
    inner.__doc__ = fn.__doc__
    return inner


def mult(a: int, b:int, c:int=1, *, d):
    """
    Multiplies four values
    """
    return a * b * c * d


mult = counter(mult)
help(mult)

from functools import wraps


def counter(fn):
    count = 0

    def inner(*args, **kwargs):
        """
        this is the inner closure
        """
        nonlocal count
        count += 1
        print('Function {0} (id={1}) was called {2} times'.format(fn.__name__, id(fn), count))
        return fn(*args, **kwargs)
    inner = wraps(fn)(inner)
    return inner


def mult(a: int, b:int, c:int=1, *, d):
    """
    Multiplies four values
    """
    return a * b * c * d


help(mult)
mult = counter(mult)
help(mult)

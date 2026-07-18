# help(print)
# help(int)


def my_func(a, b=1):
    # some comment here - not part of the code and technically not the first line
    """returns a * b

    some additional docs here

    Inputs:
    
    Outputs:
    """
    return a * b


# help(my_func)
print(my_func.__doc__)


def my_func(a: 'annotation for a',
            b: 'annotation for b' = 1) -> 'something with a long annotation':
    """Documentation for my_func"""
    return a * b


help(my_func)
print('*' * 50)
print(my_func.__doc__)
print('*' * 50)
print(my_func.__annotations__)
print('*' * 50)


x = 3
y = 5


def my_func(a: 'some character', b = max(x, y)) -> 'character a repeated ' + str(max(x, y)) + ' times':
    print(b)
    return a * max(x, y)


print(my_func('a'))
print('*' * 50)
print(my_func.__annotations__)
print('*' * 50)

x = 10
print(my_func('a'))
print('*' * 50)
print(my_func.__annotations__)
print('*' * 50)



def my_func(a: str,
            b: 'int > 0' = 1,
            *args: 'some extra positional args',
            k1: 'keyword-only argument 1',
            k2: 'keyword-only argument 2' = 100,
            **kwargs: 'some extra keyword-only arguments') -> 'something':
    print(a, b, args, k1, k2, kwargs)


help(my_func)
print(my_func.__annotations__)
my_func(1, 2, 3, 4, 5, k1 = 10, k3=300, k4 = 400)


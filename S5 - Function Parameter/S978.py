# Parameter Defaults - Beware 2
def add_item(name, quantity, unit, grocery_list):
    grocery_list.append("{0} ({1} {2})".format(name, quantity, unit))
    return grocery_list


store1 = []
store2 = []

add_item('banana', 2, 'units', store1)
add_item('milk', 1, 'liter', store1)
print(store1)
add_item('python', 1, 'medium rare', store2)
print(store2)

del store1
del store2
print()


def add_item(name, quantity, unit, grocery_list=[]):
    grocery_list.append("{0} ({1} {2})".format(name, quantity, unit))
    return grocery_list


store1 = add_item('banana', 2, 'units')
add_item('milk', 1, 'liter', store1)
print(store1)
store2 = add_item('python', 1, 'medium rare')
print(store2)
print(store1)
print(store1 is store2)
print()


def add_item(name, quantity, unit=1, grocery_list=None):
    grocery_list = grocery_list or []
    # if not grocery_list:
    #   grocery_list = []
    grocery_list.append("{0} ({1} {2})".format(name, quantity, unit))
    return grocery_list


store1 = add_item('banana', 2, 'units')
add_item('milk', 1, 'liter', store1)
print(store1)
store2 = add_item('python', 1, 'medium rare')
print(store2)
print(store1 is store2)
print('*' * 80)


def factorial(n):
    if n < 1:
        return 1
    else:
        print('calculating {0}!'.format(n))
        return n * factorial(n - 1)


print(factorial(3))
print(factorial(3))


def factorial(n, *, cache):
    if n < 1:
        return 1
    elif n in cache:
        print('cache {0}!'.format(cache[n]))
        return cache[n]
    else:
        print('calculating {0}!'.format(n))
        result = n * factorial(n - 1, cache=cache)
        cache[n] = result
        return result


cache = {}
print(factorial(3, cache=cache))
print(cache)
print(factorial(4, cache=cache))
del cache
print()


def factorial(n, cache={}):
    if n < 1:
        return 1
    elif n in cache:
        print('cache {0}!'.format(cache[n]))
        return cache[n]
    else:
        print('calculating {0}!'.format(n))
        result = n * factorial(n - 1)
        cache[n] = result
        return result


print(factorial(3))
print(factorial(4))
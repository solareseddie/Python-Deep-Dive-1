"""
Map, Filter, and Zip
Higher Order Function
A function that takes a function as a parameter and/or returns a function as its return value
Ex/
sorted
map -> More modern alternative (list comprehension and generator expressions)
filter -> More modern alternative (list comprehension and generator expressions)

The map function
map(func, *iterables)
*iterables -> variable number of iterable objects
func -> some function that takes as many args as iterables provided
map(func, *iterables) returns iterator that calculates the function applied to each element of iterables
Iterator stops as soon as one of the iterables has been exhausted so unequal lengths can be used

Ex/
l = [2, 3, 4]

def sq(x):
    return x ** 2

list(map(sq, l)) -> [4, 9, 16]

l1 = [1, 2, 3]
l2 = [10, 20, 30]

def add(x, y):
    return x + y

list(map(add, l1, l2)) -> [11, 22, 33]
list(map(lambda x, y: x + y, l1, l2))) -> [11, 22, 33]

The filter function

filter(func, iterable)
iterable -> single iterable
func -> some function that takes a single argument
filter(func, iterable) will return iterator hat comntains all elements for which function called on is Truthy
If funcion is None, returns element of iterable that are Truthy

Ex/
l = [0, 1, 2, 3, 4]
list(filter(None, l)) -> [1, 2, 3, 4]

def is_even(n):
    return n % 2 == 0

list(filter(is_even, l)) -> [0, 2, 4]
list(filter(lambda n: n % 2 == 0, l)) -> [0, 2, 4]

The zip function (not higher-order function)
zip(*iterables)
[1, 2, 3, 4]
[10, 20, 30, 40]
ZIP
(1, 10), (2, 20), (3, 30), (4, 40)

[1, 2, 3]
[10, 20, 30]
['a', 'b', 'c']
ZIP
(1, 10, 'a'), (2, 20, 'b'), (3, 30, 'c')

[1, 2, 3, 4, 5]
[10, 20, 30]
ZIP
(1, 10), (2, 20), (3, 30)

l1 = [1, 2, 3]
l2 = [10, 20, 30, 40]
l3 = 'python'
list(zip(l1, l2, l3)) -> [(1, 10, 'p'), (2, 20, 'y'), (3, 30, 't')]

l1 = range(100)
l2 = 'abcd'
list(zip(l1, l2)) -> [(0, 'a'), (1, 'b'), (2, 'c'), (3, 'd')]

List Comprehension Alternative to map
l = [2, 3, 4]

def sq(x):
    return x ** 2

list(map(sq, l)) -> [4, 9, 16]
list(map(lambda x: x**2, l)) -> [4, 9, 16]

result = []
for x in l:
    result.append(x**2) -> [4, 9, 16]

[x**2 for x in l] -> [4, 9, 16]
[<expression> for <varname> in <iterable>]

l1 = [1, 2, 3]
l2 = [10, 20, 30]
list(map(lambda x, y: x + y, l1, l2)) -> [11, 22, 33]
Remember: zip(l1, l2) -> [(1, 10), (2, 20), (3, 30)]
[x + y for x, y in zip(l1, l2)] -> [11, 22, 33]

List Comprehension Alternative to filter
l = [1, 2, 3, 4]
list(filter(lambda x: x % 2 == 0, l)) -> [2, 4]
[x for x in l if x % 2 == 0] -> [2, 4]
[<expression1> for <varname> in <iterable> if <expression2>]

Combining map and filter
l = range(10)
list(filter(lambda y: y < 25, map(lambda x: x**2, l)) -> [0, 1, 4, 9, 16]

Usingf a list comprehension is much clearer:
[x**2 for x in range(10) if x**2 < 25] -> [0, 1, 4, 9, 16]
"""
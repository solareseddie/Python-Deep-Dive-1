"""
Reducing Functions
Functions that recombine iterable recursively ending with a single value
Aggregators, Accumulators, or Folding Functions
Ex/
Finding max value in an iterable
a_0, a_1, ..., a_n-1
max(a, b) -> max of a and b
result = a_0
result = max(result, a_1)
result = max(result, a_2)
...
result = max(result, a_n-1)
-> max value in a_0, a_1, ..., a_n-1
Have not studied iterables, so will be doing sequences but works with any iterables

Using a loop
l = [5, 8, 6, 10, 9]
max_lamnda = lambda a, b: a if a > b else b

def max_sequence(sequence):
    result = sequence[0]
    for e in sequence[1:]:
            result = max(result, e)
    return result

result -> 10
Notice sequence of steps, iterating through each list using max of prior and current iterable
To calculate the min:
l = [5, 8, 6, 10, 9]
min_lambda = lambda a, b: a if a < b else b

def min_sequence(sequence):
    result = sequence[0]
    for e in sequence[1:]:
            result = min_value(result, e)
    return result

We could write

def _reduce(fn, sequence):
    result = sequence[0]
    for x in sequence[1:]:
        result = fn(result, x)
    return result

_reduce(lambda a, b,: a if a > b else b, l)
_reduce(lambda a, b,: a if a < b else b, l)

Adding all the elements in a list
add = lambda a, b: a + b
l = [5, 8, 6, 10, 9]

def _reduce(fn, sequence):
    result = sequence[0]
    for x in sequence[1:]:
        result = fn(result, x)
    return result

_reduce(add, l)

result -> 38

The functools module
Python implements function that will handle any iterable but works similar

from functools import reduce

l = [5, 8, 6, 10, 9]
reduce(lambda a, b: a if a > b else b, l) -> max -> 10
reduce(lambda a, b: a if a < b else b, l) -> min -> 5
reduce(lambda a, b: a + b) -> sum -> 38

Reduce works on any iterable

reduce(lambda a, b: a if a < b else b, {10, 5, 2, 4}) -> 2
reduce(lambda a, b: a if a < b else b, 'python') -> h
reduce(lambda a, b: a + ' ' + b, ('python', 'is', 'awesome')) -> 'python is awesome'

Built-in Reducing Functions
Common reducing functions include:
min; min([5, 8, 6, 10, 9]) -> 5
max; max([5, 8, 6, 10, 9])) -> 10
sum; sum([5, 8, 6, 10, 9])-> 38
any; any(l) -> True if any elements is truthy, False otherwise
all; all(l) -> True if all elements are truthy, False otherwise

Using reduce to reproduce any
l = [0, '', None, 100]

result = bool(0) or bool('') or bool(None) or bool(100)
Note: 0 or '' or None or 100 -> 100; we want result to be True or False so use bool()
Just repeat apply the or operator to truth values

result = bool(0)
result = result or bool('')
result = result or bool(None)
result = result or bool(100)

reduce(lambda a, b: bool(a) or bool(b), l)
reduce(lambda a, b: bool(a) and bool(b), l)

Calculating the product of all elements in an iterable
No built-in method for this; similar to adding
l = [1, 3, 5, 6]
reduce(lambda a, b: a*b, l) -> 90

Special Case: Calculating n!
n! = 1 * 2 * 3 * ... * n
5! = 1 * 2 * 3 * 4 * 5
range(1, 5) = 1, 2, 3, 4, 5
range(1, n + 1) = 1, 2, 3, ..., n

To calculate n! find product of elements in range (1, n + 1)
reduce(lambda a, b: a * b, range(1, n + 1)) -> n!

The reduce initializer
The reduce function has a third (optional) parameter: initializer (defaults to None)
If specified, essentially adding it to front of iterable
Often used to provide default case if iterable is empty

l = []
reduce(lambda x, y: x + y, l) -> ERROR

reduce(lambda x, y: x + y, l, 1) -> 1 (initializes)

l = [1, 2, 3]
reduce(lambda x, y: x + y, l, 1) -> 7 (starts with initializer value)
reduce(lambda x, y: x + y, l, 100) -> 106 (starts with initializer value)
reduce(lambda x, y: x + y, l, 0) -> 6 (better with 6)
"""
"""
The Use Case for * (Python >= 3.5)
Don't always want to unpack everything in an iterable; sometimes only first value and remaining into second variable
l = [1, 2, 3, 4, 5, 6]
a = l[0]
b = l[1:]
a, b = l[0], l[1:]
We can also use * operator
a, *b = l
Cleaner syntax and works with any iterable not just sequence types (i.e. sets and dicts)

Usage with Ordered Types
a, *b = [-10. 5, 2, 100]; a = -10, b = [5, 2, 100]
a, *b = (-10, 5, 2, 100); a = -10, b = [5, 2, 100]      STILL A LIST
a, *b = 'XYZ'; a = 'X', b = ['Y', 'Z']
a, b, *c = 1, 2, 3, 4, 5; a = 1, b = 2, c = [3, 4, 5]
a, b, *c, d = 1, 2, 3, 4, 5; a = 1, b = 2, c = [3, 4], d = 5
a, *b, c, d = 'python'; a = 'p', b = ['y', 't', 'h'], c = 'o', d = 'n'

* operator can be used once in the LHS of unpacked assignments
a, *b, *c = 1, 2, 3, 4, 5 UNDEFINED

Usage with Ordered Types
l1 = [1, 2, 3]
l2 = [4, 5, 6]
l = [*l1, *l2]
l = [1, 2, 3, 4, 5, 6]
l1 = [1, 2, 3]
l2 = 'XYZ'
l = [*l1, *l2]
l = [1, 2, 3, 'X', 'Y', 'Z']

Usage with Unordered Types (Sets/Dicts)
s = {10, -99, 3, 'd'}
print(s) -> random order
Sets and Dicts are still iterable and * operator still works
s = {10, -99, 3, 'd'}
a, *b, c = s -> RANDOM ASSIGNMENTS
Rarely used because no order
But is useful when used on RHS of expression
d1 = {'p': 1, 'y': 2}
d2 = {'t': 2, 'h': 3}
d3 = {'h': 5, 'o': 6, 'n': 7}
Note h in both d2 and d3
l = [*d1, *d2, *d3]
l = ['p', 'y', 't', 'h', 'h', 'o', 'n']
s = {*d1, *d2, *d3}
s = {'p', 'y', 't', 'h', 'o', 'n'} (ONE h)

The ** Operator
With dicts * iterates over the keys
Can we unpack the key-value pairs and use the ** operator
d1 = {'p': 1, 'y': 2}
d2 = {'t': 2, 'h': 3}
d3 = {'h': 5, 'o': 6, 'n': 7}
d = {**d1, **d2, **d3}
NOTE ** operator cant be used in the LHS
d = {'p': 1, 'y': 2, 't': 3, 'h':5, 'o':6, 'n':7}
Value of 5 for h got overwrote the 4 because d3 came last
Again, order not guaranteed
Can use to add key-value pairs into dictionary literal
d1 = {'a': 1, 'b': 2}
{'a': 10, 'c': 3, **d1} -> {'a': 1, 'b': 2, 'c': 3}
NOTE That **d1 came after so 1 overwrote 10
{ **d1, 'a': 10, 'c': 3} -> {'a': 10, 'b': 2, 'c': 3}
Again, order not guaranteed

Nested Unpacking
l = [1, 2, [3, 4]]
a, b, c = l; a = 1, b = 2, c = [3, 4]
d, e = c; d = 3, e = 4
Two steps to unpack; or
a, b, (c, d) = [1, 2, [3, 4]]; a = 1, b = 2, c = 3, d = 4
Since strings are iterable too
a, *b, (c, d, e) = [1, 2, 3, 'XYZ']; a = 1, b = [2, 3], c = 'X', d = 'Y', e = 'Z'

Can only use * operator once in LHS
a, *b, (c, *d) = [1, 2, 3, 'python']
This is fine because * is in nested tuple
a = 1, b = [2, 3], c = 'p', d = ['y', 't', 'h', 'o', 'n']
Try doing the same thing using slicing
"""
"""
Side note on tuples
(1, 2, 3) ; Tuple defined by comma not parenthesis
1, 2, 3 also a tuple (no parenthesis)
(1) not a tuple it's an integer (int)
1, will create a tuple or (1, )
() will create an empty tuple or tuple()

Packed Values
Values that are bundled; Tuples & Lists t = (1, 2, 3) or l = [1, 2, 3]
Strings as well s = 'python'
Sets and dictionaries set = {1, 2, 3} and d = {'a': 1, 'b': 2, 'c': 3}
Any iterable can be considered a packed value

Unpacking Packed Values
Splitting packed values into individual variables contained in list or tuple
a, b, c = [1, 2, 3]; 3 elements in list and need 3 variables to unpack \
a -> 1, b -> 2, c -> 3
Unpacking individual variables based on relative positions

Unpacking other Iterables
a, b, c = 10, 20, 'hello'; a -> 10, b -> 20, c -> 'hello'
a, b, c = 'XYZ'; a -> X, b -> Y, c -> Z
a = 10
b = 20
written like a, b = 10, 20
Unpacking works with any iterable types
for e in 10, 20, 'hello' -> loop returns 10, 20, 'hello'
for e in 'XYZ' -> look returns 'X', 'Y', 'Z'

Application
Swapping values
a = 10; b = 20; -> b = 20, a = 10
Traditionally need a temp value to swap
a, b = b, a
Works because Python evaluates RHS which is a tuple then unpacks this tuple and assigns

Unpacking Sets and Dictionaries
d = {'key1': 1, 'key2': 2, 'key3': 3}
for e in d: -> e iterates through keys
When unpacking d, we unpack keys of d
a, b, c = d; a = 'key1', b = 'key2', c = 'key3' orr mixed (NOT ORDERED)
Dictionaries and Sets are unordered so while you can iterate, it may be a different order (no guarantee of order)
Rare to unpack dictionaries and sets
s = {'p', 'y', 't', 'h', 'o', 'n'}
for c in s: print(c) might print pthnoy or python etc...
a, b, c, d, e, f = s -> MIXED

"""